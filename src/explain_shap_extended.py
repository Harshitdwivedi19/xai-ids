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

def run_extended_shap():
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
    class_names = data["class_names"]

    np.random.seed(42)
    bg_idx = np.random.choice(X_train.shape[0], min(20, X_train.shape[0]), replace=False)
    test_idx = np.random.choice(X_test.shape[0], min(40, X_test.shape[0]), replace=False)
    
    X_bg = X_train[bg_idx]
    X_sample = X_test[test_idx]

    X_sample_df = pd.DataFrame(X_sample, columns=feature_names)

    feature_importance_records = []

    # Models to analyze
    target_models = {
        "Random Forest": ("random_forest.pkl", "ml"),
        "XGBoost": ("xgboost.pkl", "ml"),
        "Decision Tree": ("decision_tree.pkl", "ml"),
        "MLP": ("mlp.keras", "dl")
    }

    for name, (filename, mtype) in target_models.items():
        filepath = models_dir / filename
        if not filepath.exists():
            print(f"File {filepath} not found. Skipping {name}.")
            continue

        print(f"=== Generating Multi-Plot SHAP Suite for {name} ===")
        safe_name = name.lower().replace(" ", "_")

        try:
            if mtype == "ml":
                model = joblib.load(filepath)
                if name in ["Decision Tree", "Random Forest"]:
                    explainer = shap.TreeExplainer(model)
                    shap_values = explainer.shap_values(X_sample)
                else:
                    explainer = shap.Explainer(model.predict_proba, X_bg)
                    shap_values = explainer(X_sample_df).values
            else:
                dl_model = load_model(filepath)
                def predict_wrapper(x):
                    x_adapted = adapt_input(x, dl_model)
                    return dl_model.predict(x_adapted, batch_size=128, verbose=0)

                explainer = shap.KernelExplainer(predict_wrapper, X_bg)
                shap_values = explainer.shap_values(X_sample[:20], l1_reg="num_features(10)")

            # Select target matrix
            if isinstance(shap_values, list):
                shap_vals_matrix = shap_values[1] if len(shap_values) > 1 else shap_values[0]
            elif len(np.shape(shap_values)) == 3:
                shap_vals_matrix = np.mean(np.abs(shap_values), axis=-1)
            else:
                shap_vals_matrix = shap_values

            # 1. SHAP Beeswarm Plot
            plt.clf()
            plt.figure(figsize=(10, 8))
            shap.summary_plot(shap_vals_matrix, X_sample_df.iloc[:len(shap_vals_matrix)], feature_names=feature_names, show=False)
            plt.title(f"SHAP Beeswarm Summary Plot - {name}", fontsize=14, pad=15)
            plt.tight_layout()
            plt.savefig(shap_dir / f"shap_{safe_name}_beeswarm.png", dpi=300, bbox_inches="tight")
            plt.savefig(figures_dir / f"shap_{safe_name}_beeswarm.png", dpi=300, bbox_inches="tight")
            plt.close()

            # 2. SHAP Bar Plot
            plt.clf()
            plt.figure(figsize=(10, 8))
            shap.summary_plot(shap_vals_matrix, X_sample_df.iloc[:len(shap_vals_matrix)], feature_names=feature_names, plot_type="bar", show=False)
            plt.title(f"SHAP Feature Importance Bar Plot - {name}", fontsize=14, pad=15)
            plt.tight_layout()
            plt.savefig(shap_dir / f"shap_{safe_name}_bar.png", dpi=300, bbox_inches="tight")
            plt.savefig(figures_dir / f"shap_{safe_name}_bar.png", dpi=300, bbox_inches="tight")
            plt.close()

            # 3. SHAP Waterfall Plot (Instance 0)
            try:
                plt.clf()
                plt.figure(figsize=(10, 6))
                # Create Explanation object for waterfall plot
                base_val = float(np.mean(shap_vals_matrix))
                exp = shap.Explanation(
                    values=shap_vals_matrix[0],
                    base_values=base_val,
                    data=X_sample[0],
                    feature_names=feature_names
                )
                shap.waterfall_plot(exp, max_display=10, show=False)
                plt.title(f"SHAP Local Waterfall Explanation - {name} (Sample Packet #1)", fontsize=13, pad=15)
                plt.tight_layout()
                plt.savefig(shap_dir / f"shap_{safe_name}_waterfall.png", dpi=300, bbox_inches="tight")
                plt.savefig(figures_dir / f"shap_{safe_name}_waterfall.png", dpi=300, bbox_inches="tight")
                plt.close()
            except Exception as e_wf:
                print(f"Note: Waterfall plot skipped for {name}: {e_wf}")

            # Calculate feature ranking summary
            mean_abs_shap = np.mean(np.abs(shap_vals_matrix), axis=0)
            for feat, score in zip(feature_names, mean_abs_shap):
                feature_importance_records.append({
                    "Model": name,
                    "Feature": feat,
                    "Mean_SHAP_Score": score
                })

            print(f"Successfully generated SHAP suite for {name}.")

        except Exception as e:
            print(f"Error computing extended SHAP for {name}: {e}")

    # Export numeric SHAP feature importances
    if feature_importance_records:
        fi_df = pd.DataFrame(feature_importance_records)
        fi_df = fi_df.sort_values(by=["Model", "Mean_SHAP_Score"], ascending=[True, False]).reset_index(drop=True)
        fi_df.to_csv(results_dir / "shap_feature_importance.csv", index=False)
        print(f"Saved numeric SHAP rankings to {results_dir / 'shap_feature_importance.csv'}")

if __name__ == "__main__":
    run_extended_shap()
