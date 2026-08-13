import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import io
import time
import joblib
import numpy as np
import pandas as pd
import tensorflow as tf
from tensorflow.keras.models import load_model

from src.preprocess import load_and_preprocess_ml, DROP_COLUMNS
from src.train_dl import adapt_input

PROJECT_ROOT = Path(__file__).resolve().parent.parent

class IDSPredictor:
    def __init__(self):
        self.models_dir = PROJECT_ROOT / "models"
        self.results_dir = PROJECT_ROOT / "results"
        self.csv_path = (
            PROJECT_ROOT
            / "dataset"
            / "Edge-IIoTset dataset"
            / "Selected dataset for ML and DL"
            / "ML-EdgeIIoT-dataset.csv"
        )
        self._data_cache = None

    def get_data(self):
        if self._data_cache is None:
            print("Loading telemetry data...")
            self._data_cache = load_and_preprocess_ml(self.csv_path)
        return self._data_cache

    def load_model_instance(self, model_name):
        model_files = {
            "Random Forest": "random_forest.pkl",
            "XGBoost": "xgboost.pkl",
            "Decision Tree": "decision_tree.pkl",
            "Logistic Regression": "logistic_regression.pkl",
            "MLP": "mlp.keras"
        }
        filename = model_files.get(model_name)
        if not filename:
            return None

        filepath = self.models_dir / filename
        if not filepath.exists():
            return None

        if filename.endswith(".pkl"):
            return ("ml", joblib.load(filepath))
        else:
            return ("dl", load_model(filepath))

    def predict_sample(self, model_name, sample_idx):
        data = self.get_data()
        X_test = data["X_test"]
        y_test = data["y_test"]
        class_names = data["class_names"]

        instance = X_test[sample_idx]
        actual_label_id = y_test[sample_idx]
        actual_class = class_names[actual_label_id]

        m_info = self.load_model_instance(model_name)
        if m_info is None:
            return None

        mtype, model = m_info

        start_t = time.time()
        if mtype == "ml":
            probs = model.predict_proba(instance.reshape(1, -1))[0]
        else:
            inst_adapted = adapt_input(instance.reshape(1, -1), model)
            probs = model.predict(inst_adapted, verbose=0)[0]
        latency = (time.time() - start_t) * 1000.0

        pred_id = int(np.argmax(probs))
        pred_class = class_names[pred_id]
        confidence = float(probs[pred_id])

        return {
            "predicted_class": pred_class,
            "actual_class": actual_class,
            "confidence": confidence,
            "latency_ms": latency,
            "probabilities": probs,
            "class_names": class_names,
            "instance_values": instance,
            "feature_names": data["feature_names"]
        }

    def predict_custom_vector(self, model_name, feature_vector):
        data = self.get_data()
        class_names = data["class_names"]

        m_info = self.load_model_instance(model_name)
        if m_info is None:
            return None

        mtype, model = m_info

        start_t = time.time()
        if mtype == "ml":
            probs = model.predict_proba(feature_vector.reshape(1, -1))[0]
        else:
            inst_adapted = adapt_input(feature_vector.reshape(1, -1), model)
            probs = model.predict(inst_adapted, verbose=0)[0]
        latency = (time.time() - start_t) * 1000.0

        pred_id = int(np.argmax(probs))
        pred_class = class_names[pred_id]
        confidence = float(probs[pred_id])

        return {
            "predicted_class": pred_class,
            "confidence": confidence,
            "latency_ms": latency,
            "probabilities": probs,
            "class_names": class_names
        }

    def preprocess_uploaded_df(self, df_upload):
        data = self.get_data()
        feature_names = data["feature_names"]
        scaler = data["scaler"]
        encoders = data["encoders"]

        df_clean = df_upload.copy()
        df_clean = df_clean.drop(columns=DROP_COLUMNS, errors="ignore")
        if "Attack_type" in df_clean.columns:
            df_clean = df_clean.drop(columns=["Attack_type"])
        if "Attack_label" in df_clean.columns:
            df_clean = df_clean.drop(columns=["Attack_label"])

        # Align columns
        for col in feature_names:
            if col not in df_clean.columns:
                df_clean[col] = 0

        df_clean = df_clean[feature_names]

        # Encode categorical columns
        for col in df_clean.select_dtypes(include=["object"]).columns:
            if col in encoders:
                le = encoders[col]
                # Map unseen categories to 0
                df_clean[col] = df_clean[col].astype(str).map(
                    lambda s: le.transform([s])[0] if s in le.classes_ else 0
                )
            else:
                df_clean[col] = pd.to_numeric(df_clean[col], errors="coerce").fillna(0)

        df_clean = df_clean.replace([np.inf, -np.inf], np.nan).fillna(0)
        X_scaled = scaler.transform(df_clean)
        return X_scaled

    def get_sample_csv_bytes(self):
        """
        Return a sample 10-row CSV file containing realistic telemetry for user download.
        """
        data = self.get_data()
        raw_X = data["raw_X"].iloc[:10]
        return raw_X.to_csv(index=False).encode("utf-8")

    def get_sample_presets(self):
        data = self.get_data()
        y_test = data["y_test"]
        class_names = data["class_names"]

        presets = {}
        for target in ["Normal", "DDoS_UDP", "SQL_injection", "Ransomware", "Backdoor"]:
            if target in class_names:
                class_id = class_names.index(target)
                matches = np.where(y_test == class_id)[0]
                if len(matches) > 0:
                    presets[target] = matches[0]

        return presets
