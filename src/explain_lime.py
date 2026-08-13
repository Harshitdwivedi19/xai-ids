import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import lime
from lime import lime_tabular
import tensorflow as tf
from tensorflow.keras.models import load_model

from src.preprocess import load_and_preprocess_ml
from src.train_dl import adapt_input

def run_lime_analysis():
    project_root = Path(__file__).resolve().parent.parent
    models_dir = project_root / "models"
    results_dir = project_root / "results"
    lime_dir = results_dir / "lime_plots"
    figures_dir = project_root / "figures"

    lime_dir.mkdir(exist_ok=True, parents=True)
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
    y_test = data["y_test"]
    feature_names = data["feature_names"]
    class_names = data["class_names"]

    # Fit LIME Tabular Explainer
    explainer = lime_tabular.LimeTabularExplainer(
        training_data=X_train,
        feature_names=feature_names,
        class_names=[str(c) for c in class_names],
        mode="classification",
        random_state=42
    )

    lime_rule_records = []

    # Target test instances for specific attacks
    attack_samples = {
        "Random Forest": ("random_forest.pkl", "ml", 0, "DDoS_UDP"),
        "XGBoost": ("xgboost.pkl", "ml", 5, "SQL_injection"),
        "MLP": ("mlp.keras", "dl", 10, "Ransomware")
    }

    for model_name, (filename, mtype, idx, attack_label) in attack_samples.items():
        filepath = models_dir / filename
        if not filepath.exists():
            print(f"Model file {filepath} not found. Skipping LIME for {model_name}.")
            continue

        print(f"=== Computing LIME Local Explanation for {model_name} ({attack_label} Packet) ===")
        sample_instance = X_test[idx]

        if mtype == "ml":
            model = joblib.load(filepath)
            predict_fn = model.predict_proba
        else:
            dl_model = load_model(filepath)
            def predict_fn(x):
                x_adapted = adapt_input(x, dl_model)
                return dl_model.predict(x_adapted, batch_size=128, verbose=0)

        # Generate LIME explanation for top predicted class
        probs = predict_fn(sample_instance.reshape(1, -1))[0]
        top_class = np.argmax(probs)
        pred_class_name = class_names[top_class] if top_class < len(class_names) else str(top_class)

        exp = explainer.explain_instance(
            data_row=sample_instance,
            predict_fn=predict_fn,
            num_features=10,
            top_labels=1
        )

        # Extract features and weights for explanation
        exp_list = exp.as_list(label=top_class)
        features, weights = zip(*exp_list)

        # Plot LIME Bar Chart
        plt.figure(figsize=(10, 6))
        colors = ["#2b5c8f" if w > 0 else "#d95f02" for w in weights]
        y_pos = np.arange(len(features))
        
        plt.barh(y_pos, weights, color=colors, align="center")
        plt.yticks(y_pos, features, fontsize=10)
        plt.xlabel("LIME Feature Weight / Contribution", fontsize=12)
        plt.title(f"LIME Rule Explanation: {model_name}\nTarget Prediction: {pred_class_name} (Confidence: {probs[top_class]:.2%})", fontsize=13, fontweight="bold", pad=15)
        plt.axvline(x=0, color="black", linestyle="--", linewidth=0.8)
        plt.grid(axis="x", linestyle="--", alpha=0.5)
        plt.tight_layout()

        safe_name = model_name.lower().replace(" ", "_")
        safe_attack = attack_label.lower()
        save_file = f"lime_{safe_name}_{safe_attack}.png"

        plt.savefig(lime_dir / save_file, dpi=300, bbox_inches="tight")
        plt.savefig(figures_dir / save_file, dpi=300, bbox_inches="tight")
        plt.close()
        print(f"Saved LIME plot to {lime_dir / save_file}")

        # Collect rule records
        for feat_rule, w in exp_list:
            lime_rule_records.append({
                "Model": model_name,
                "Attack_Type": attack_label,
                "Predicted_Class": pred_class_name,
                "Rule_Condition": feat_rule,
                "Weight": w
            })

    # Save rule records to CSV
    if lime_rule_records:
        rules_df = pd.DataFrame(lime_rule_records)
        rules_df.to_csv(results_dir / "lime_feature_rules.csv", index=False)
        print(f"Saved LIME feature rules to {results_dir / 'lime_feature_rules.csv'}")

if __name__ == "__main__":
    run_lime_analysis()
