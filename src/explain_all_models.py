import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import shap
import tensorflow as tf
from tensorflow.keras.models import load_model

from src.preprocess import load_and_preprocess_ml
from src.train_dl import adapt_input

def generate_all_explanations():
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

    print("Loading dataset for extended XAI generation across all 8 models...")
    data = load_and_preprocess_ml(csv_path)
    X_train = data["X_train"]
    X_test = data["X_test"]
    feature_names = data["feature_names"]

    np.random.seed(42)
    bg_idx = np.random.choice(X_train.shape[0], min(15, X_train.shape[0]), replace=False)
    test_idx = np.random.choice(X_test.shape[0], min(20, X_test.shape[0]), replace=False)
    
    X_bg = X_train[bg_idx]
    X_sample = X_test[test_idx]
    X_sample_df = pd.DataFrame(X_sample, columns=feature_names)

    # All 8 Models
    all_models = {
        "Random Forest": ("random_forest.pkl", "ml"),
        "XGBoost": ("xgboost.pkl", "ml"),
        "Decision Tree": ("decision_tree.pkl", "ml"),
        "Logistic Regression": ("logistic_regression.pkl", "ml"),
        "MLP": ("mlp.keras", "dl"),
        "LSTM": ("lstm.keras", "dl"),
        "GRU": ("gru.keras", "dl"),
        "BiLSTM": ("bilstm.keras", "dl")
    }

    for name, (filename, mtype) in all_models.items():
        filepath = models_dir / filename
        if not filepath.exists():
            print(f"Skipping {name}: file {filename} not found.")
            continue

        safe_name = name.lower().replace(" ", "_")
        print(f"\nProcessing SHAP explanations for model: {name}...")

        try:
            if mtype == "ml":
                model = joblib.load(filepath)
                if hasattr(model, "predict_proba"):
                    explainer = shap.KernelExplainer(model.predict_proba, X_bg)
                else:
                    explainer = shap.Explainer(model.predict, X_bg)
                shap_values = explainer.shap_values(X_sample)
            else:
                model = load_model(filepath)
                def dl_predict(x):
                    x_adapted = adapt_input(x, model)
                    return model.predict(x_adapted, verbose=0)
                explainer = shap.KernelExplainer(dl_predict, X_bg)
                shap_values = explainer.shap_values(X_sample)

            if isinstance(shap_values, list):
                shap_val_array = shap_values[0]
            elif isinstance(shap_values, np.ndarray) and len(shap_values.shape) == 3:
                shap_val_array = shap_values[:, :, 0]
            else:
                shap_val_array = shap_values

            # 1. Beeswarm Plot
            plt.figure(figsize=(10, 6))
            shap.summary_plot(shap_val_array, X_sample_df, show=False)
            plt.title(f"SHAP Beeswarm Summary - {name}", fontsize=14, pad=15)
            plt.tight_layout()
            p1 = shap_dir / f"shap_{safe_name}_beeswarm.png"
            p1_fig = figures_dir / f"shap_{safe_name}_beeswarm.png"
            plt.savefig(p1, dpi=200, bbox_inches='tight')
            plt.savefig(p1_fig, dpi=200, bbox_inches='tight')
            plt.close()

            # 2. Bar Plot
            plt.figure(figsize=(10, 6))
            shap.summary_plot(shap_val_array, X_sample_df, plot_type="bar", show=False)
            plt.title(f"SHAP Feature Importance Bar - {name}", fontsize=14, pad=15)
            plt.tight_layout()
            p2 = shap_dir / f"shap_{safe_name}_bar.png"
            p2_fig = figures_dir / f"shap_{safe_name}_bar.png"
            plt.savefig(p2, dpi=200, bbox_inches='tight')
            plt.savefig(p2_fig, dpi=200, bbox_inches='tight')
            plt.close()

            # 3. Waterfall Plot
            plt.figure(figsize=(10, 6))
            single_explanation = shap.Explanation(
                values=shap_val_array[0],
                base_values=np.mean(shap_val_array[0]),
                data=X_sample[0],
                feature_names=feature_names
            )
            shap.plots.waterfall(single_explanation, show=False)
            plt.title(f"SHAP Local Waterfall Explanation - {name}", fontsize=14, pad=15)
            plt.tight_layout()
            p3 = shap_dir / f"shap_{safe_name}_waterfall.png"
            p3_fig = figures_dir / f"shap_{safe_name}_waterfall.png"
            plt.savefig(p3, dpi=200, bbox_inches='tight')
            plt.savefig(p3_fig, dpi=200, bbox_inches='tight')
            plt.close()

            print(f"[OK] Generated SHAP Beeswarm, Bar, and Waterfall plots for {name}.")

        except Exception as e:
            print(f"[ERROR] Error generating SHAP for {name}: {e}")

if __name__ == "__main__":
    generate_all_explanations()
