import os
import sys
import joblib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_DIR = os.path.join(BASE_DIR, 'dataset')
SAVED_MODELS_DIR = os.path.join(BASE_DIR, 'saved_models')
FIGURES_DIR = os.path.join(BASE_DIR, 'figures')

def run_base_shap():
    try:
        import shap
    except ImportError:
        print("SHAP package not installed. Install via pip install shap")
        sys.exit(1)
        
    test_path = os.path.join(DATASET_DIR, 'UNSW_NB15_testing-set.csv')
    if not os.path.exists(test_path):
        print(f"Error: Test dataset missing in {DATASET_DIR}")
        sys.exit(1)
        
    print("Loading test data for SHAP analysis...")
    df_test = pd.read_csv(test_path)
    if 'id' in df_test.columns:
        df_test = df_test.drop(columns=['id'])
        
    X_test = df_test.drop(columns=['label', 'attack_cat'], errors='ignore')
    
    scaler = joblib.load(os.path.join(SAVED_MODELS_DIR, 'scaler.joblib'))
    feature_names = joblib.load(os.path.join(SAVED_MODELS_DIR, 'feature_names.joblib'))
    
    for col in X_test.select_dtypes(include=['object']).columns:
        from sklearn.preprocessing import LabelEncoder
        le = LabelEncoder()
        X_test[col] = le.fit_transform(X_test[col].astype(str))
        
    X_test_scaled = scaler.transform(X_test)
    X_test_df = pd.DataFrame(X_test_scaled, columns=feature_names)
    
    # Load Random Forest model
    rf_model_path = os.path.join(SAVED_MODELS_DIR, 'base_random_forest_model.joblib')
    if not os.path.exists(rf_model_path):
        print(f"Error: Model file {rf_model_path} not found. Run train_base_models.py first!")
        sys.exit(1)
        
    rf_model = joblib.load(rf_model_path)
    
    print("Computing TreeExplainer SHAP values on 500 test samples...")
    sample_df = X_test_df.sample(n=min(500, len(X_test_df)), random_state=42)
    
    explainer = shap.TreeExplainer(rf_model)
    shap_values = explainer.shap_values(sample_df)
    
    # Handle multi-class / binary SHAP shape output
    if isinstance(shap_values, list):
        vals = shap_values[1]  # Attack class attributions
    else:
        vals = shap_values
        
    # Plot 1: SHAP Summary Bar Plot
    plt.figure(figsize=(10, 6))
    shap.summary_plot(vals, sample_df, plot_type="bar", show=False)
    plt.title("Base Paper SHAP Feature Importance Bar Plot (UNSW-NB15 Benchmark)")
    plt.tight_layout()
    bar_path = os.path.join(FIGURES_DIR, "base_shap_summary_bar.png")
    plt.savefig(bar_path, dpi=300)
    plt.close()
    print(f"SHAP Bar Plot saved to {bar_path}")
    
    # Plot 2: SHAP Beeswarm Summary Plot
    plt.figure(figsize=(10, 6))
    shap.summary_plot(vals, sample_df, show=False)
    plt.title("Base Paper SHAP Beeswarm Summary Plot (UNSW-NB15 Benchmark)")
    plt.tight_layout()
    beeswarm_path = os.path.join(FIGURES_DIR, "base_shap_beeswarm.png")
    plt.savefig(beeswarm_path, dpi=300)
    plt.close()
    print(f"SHAP Beeswarm Plot saved to {beeswarm_path}")

if __name__ == '__main__':
    run_base_shap()
