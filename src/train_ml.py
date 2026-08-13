import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import joblib
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier

from src.preprocess import load_and_preprocess_ml
from src.evaluate import evaluate_model, plot_multiclass_roc, plot_multiclass_pr

def run_ml_pipeline():
    project_root = Path(__file__).resolve().parent.parent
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
    y_train = data["y_train"]
    y_test = data["y_test"]
    feature_names = data["feature_names"]
    class_names = data["class_names"]

    models = {
        "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
        "Decision Tree": DecisionTreeClassifier(random_state=42),
        "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1),
        "XGBoost": XGBClassifier(random_state=42, eval_metric="mlogloss", n_jobs=-1)
    }

    results = []
    trained_models = {}

    models_dir = project_root / "models"
    results_dir = project_root / "results"
    figures_dir = project_root / "figures"
    
    models_dir.mkdir(exist_ok=True)
    results_dir.mkdir(exist_ok=True)
    figures_dir.mkdir(exist_ok=True)
    (results_dir / "roc_curves").mkdir(exist_ok=True)

    for name, model in models.items():
        metrics = evaluate_model(model, X_train, X_test, y_train, y_test, model_name=name)
        trained_model = metrics["Model Object"]
        trained_models[name] = trained_model

        results.append({
            "Model": name,
            "Accuracy": metrics["Accuracy"],
            "Precision": metrics["Precision"],
            "Recall": metrics["Recall"],
            "F1 Score": metrics["F1 Score"],
            "Training Time": metrics["Training Time"],
            "Testing Time": metrics["Testing Time"]
        })

    # Save models
    joblib.dump(trained_models["Logistic Regression"], models_dir / "logistic_regression.pkl")
    joblib.dump(trained_models["Decision Tree"], models_dir / "decision_tree.pkl")
    joblib.dump(trained_models["Random Forest"], models_dir / "random_forest.pkl")
    joblib.dump(trained_models["XGBoost"], models_dir / "xgboost.pkl")
    print(f"All ML models successfully saved to {models_dir}")

    # Save results dataframe
    results_df = pd.DataFrame(results)
    results_df.to_csv(results_dir / "ml_results.csv", index=False)
    print(f"ML results saved to {results_dir / 'ml_results.csv'}")

    # Save ROC and PR curves
    num_classes = len(class_names)
    plot_multiclass_roc(trained_models, X_test, y_test, num_classes, results_dir / "roc_curves" / "roc_ml.png")
    plot_multiclass_roc(trained_models, X_test, y_test, num_classes, figures_dir / "roc_ml.png")
    plot_multiclass_pr(trained_models, X_test, y_test, num_classes, figures_dir / "pr_ml.png")

    return results_df, trained_models

if __name__ == "__main__":
    run_ml_pipeline()
