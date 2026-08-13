import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import shap
import tensorflow as tf
from tensorflow.keras.models import load_model

from src.preprocess import load_and_preprocess_ml
from src.train_dl import adapt_input

def run_shap_analysis():
    project_root = Path(__file__).resolve().parent.parent
    models_dir = project_root / "models"
    results_dir = project_root / "results"
    shap_dir = results_dir / "shap_plots"
    figures_dir = project_root / "figures"

    shap_dir.mkdir(exist_ok=True, parents=True)
    figures_dir.mkdir(exist_ok=True, parents=True)

    csv_path = (
        project_root
        / "dataset"
        / "Edge-IIoTset dataset"
        / "Selected dataset for ML and DL"
        / "ML-EdgeIIoT-dataset.csv"
    )

    data = load_and_preprocess_ml(csv_path)
    X_train = data["X_train"]
    X_test = data["X_test"]
    feature_names = data["feature_names"]

    np.random.seed(42)
    bg_idx = np.random.choice(X_train.shape[0], min(10, X_train.shape[0]), replace=False)
    test_idx = np.random.choice(X_test.shape[0], min(25, X_test.shape[0]), replace=False)
    
    X_bg = X_train[bg_idx]
    X_sample = X_test[test_idx]

    X_sample_df = pd.DataFrame(X_sample, columns=feature_names)

    # 1. SHAP for ML Models
    ml_models = {
        "Logistic Regression": "logistic_regression.pkl",
        "Decision Tree": "decision_tree.pkl",
        "Random Forest": "random_forest.pkl",
        "XGBoost": "xgboost.pkl"
    }

    for name, filename in ml_models.items():
        filepath = models_dir / filename
        if not filepath.exists():
            continue

        print(f"--- Computing SHAP for ML Model: {name} ---")
        model = joblib.load(filepath)

        try:
            if name in ["Decision Tree", "Random Forest"]:
                explainer = shap.TreeExplainer(model)
                shap_values = explainer.shap_values(X_sample)
            else:
                explainer = shap.KernelExplainer(model.predict_proba, X_bg)
                shap_values = explainer.shap_values(X_sample, l1_reg="num_features(10)")

            if isinstance(shap_values, list):
                shap_vals_plot = shap_values[1] if len(shap_values) > 1 else shap_values[0]
            elif len(np.shape(shap_values)) == 3:
                shap_vals_plot = np.mean(np.abs(shap_values), axis=-1)
            else:
                shap_vals_plot = shap_values

            plt.clf()
            plt.figure(figsize=(10, 8))
            shap.summary_plot(shap_vals_plot, X_sample_df, feature_names=feature_names, show=False)
            plt.title(f"SHAP Feature Importance - {name}", fontsize=14, pad=15)
            plt.tight_layout()

            safe_name = name.lower().replace(" ", "_")
            plt.savefig(shap_dir / f"shap_{safe_name}.png", dpi=300, bbox_inches="tight")
            plt.savefig(figures_dir / f"shap_{safe_name}.png", dpi=300, bbox_inches="tight")
            plt.close()
            print(f"Saved SHAP plot for {name} to {shap_dir / f'shap_{safe_name}.png'}")
        except Exception as e:
            print(f"Error computing SHAP for ML model {name}: {e}")

    # 2. SHAP for DL Models
    dl_models = {
        "MLP": "mlp.keras",
        "LSTM": "lstm.keras",
        "GRU": "gru.keras",
        "BiLSTM": "bilstm.keras"
    }

    for name, filename in dl_models.items():
        filepath = models_dir / filename
        if not filepath.exists():
            continue

        print(f"--- Computing SHAP for DL Model: {name} ---")
        try:
            dl_model = load_model(filepath)

            def predict_wrapper(x):
                x_adapted = adapt_input(x, dl_model)
                probs = dl_model.predict(x_adapted, batch_size=128, verbose=0)
                return probs

            explainer = shap.KernelExplainer(predict_wrapper, X_bg)
            shap_values = explainer.shap_values(X_sample[:15], l1_reg="num_features(10)")

            if isinstance(shap_values, list):
                shap_vals_dl = shap_values[1] if len(shap_values) > 1 else shap_values[0]
            elif len(np.shape(shap_values)) == 3:
                shap_vals_dl = np.mean(np.abs(shap_values), axis=-1)
            else:
                shap_vals_dl = shap_values

            plt.clf()
            plt.figure(figsize=(10, 8))
            shap.summary_plot(shap_vals_dl, X_sample_df[:15], feature_names=feature_names, show=False)
            plt.title(f"SHAP Feature Importance - {name}", fontsize=14, pad=15)
            plt.tight_layout()

            safe_name = name.lower()
            plt.savefig(shap_dir / f"shap_{safe_name}.png", dpi=300, bbox_inches="tight")
            plt.savefig(figures_dir / f"shap_{safe_name}.png", dpi=300, bbox_inches="tight")
            plt.close()
            print(f"Saved DL SHAP plot for {name} to {shap_dir / f'shap_{safe_name}.png'}")
        except Exception as e:
            print(f"Error computing SHAP for DL model {name}: {e}")

if __name__ == "__main__":
    run_shap_analysis()
