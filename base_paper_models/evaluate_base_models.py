import os
import sys
import time
import json
import joblib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_DIR = os.path.join(BASE_DIR, 'dataset')
SAVED_MODELS_DIR = os.path.join(BASE_DIR, 'saved_models')
RESULTS_DIR = os.path.join(BASE_DIR, 'results')
FIGURES_DIR = os.path.join(BASE_DIR, 'figures')

def evaluate_base_models():
    train_path = os.path.join(DATASET_DIR, 'UNSW_NB15_training-set.csv')
    test_path = os.path.join(DATASET_DIR, 'UNSW_NB15_testing-set.csv')
    
    if not os.path.exists(test_path):
        print(f"Error: Test dataset missing in {DATASET_DIR}")
        sys.exit(1)
        
    print("Loading test data and saved artifacts...")
    df_test = pd.read_csv(test_path)
    if 'id' in df_test.columns:
        df_test = df_test.drop(columns=['id'])
        
    y_test = df_test['label']
    X_test = df_test.drop(columns=['label', 'attack_cat'], errors='ignore')
    
    scaler = joblib.load(os.path.join(SAVED_MODELS_DIR, 'scaler.joblib'))
    feature_names = joblib.load(os.path.join(SAVED_MODELS_DIR, 'feature_names.joblib'))
    
    # Handle encoding
    for col in X_test.select_dtypes(include=['object']).columns:
        from sklearn.preprocessing import LabelEncoder
        le = LabelEncoder()
        X_test[col] = le.fit_transform(X_test[col].astype(str))
        
    X_test_scaled = scaler.transform(X_test)
    
    model_files = {
        'Decision Tree': 'base_decision_tree_model.joblib',
        'Random Forest': 'base_random_forest_model.joblib',
        'XGBoost': 'base_xgboost_model.joblib',
        'Multi-Layer Perceptron': 'base_multi-layer_perceptron_model.joblib',
        'Logistic Regression': 'base_logistic_regression_model.joblib'
    }
    
    benchmark_results = []
    
    print("\n--- Evaluating Base Paper Models on UNSW-NB15 Test Set ---")
    for name, filename in model_files.items():
        filepath = os.path.join(SAVED_MODELS_DIR, filename)
        if not os.path.exists(filepath):
            continue
            
        model = joblib.load(filepath)
        
        start_time = time.time()
        y_pred = model.predict(X_test_scaled)
        test_time = round(time.time() - start_time, 4)
        
        acc = round(accuracy_score(y_test, y_pred), 4)
        prec = round(precision_score(y_test, y_pred, average='macro'), 4)
        rec = round(recall_score(y_test, y_pred, average='macro'), 4)
        f1 = round(f1_score(y_test, y_pred, average='macro'), 4)
        
        result_item = {
            'Model Name': name,
            'Accuracy': acc,
            'Precision': prec,
            'Recall': rec,
            'F1 Score': f1,
            'Testing Time (s)': test_time
        }
        benchmark_results.append(result_item)
        print(f"{name:<25} | Acc: {acc:.4f} | Prec: {prec:.4f} | Rec: {rec:.4f} | F1: {f1:.4f} | Test Time: {test_time}s")
        
        # Plot confusion matrix
        cm = confusion_matrix(y_test, y_pred)
        plt.figure(figsize=(6, 5))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=['Normal', 'Attack'], yticklabels=['Normal', 'Attack'])
        plt.title(f'Confusion Matrix - Base {name}')
        plt.ylabel('Actual Label')
        plt.xlabel('Predicted Label')
        plt.tight_layout()
        plt.savefig(os.path.join(FIGURES_DIR, f"cm_{name.lower().replace(' ', '_')}.png"), dpi=300)
        plt.close()

    # Save JSON results
    with open(os.path.join(RESULTS_DIR, 'base_models_results.json'), 'w') as f:
        json.dump(benchmark_results, f, indent=4)
        
    # Generate Markdown Summary
    md_content = "# Base Paper Model Performance Summary (UNSW-NB15 Benchmark)\n\n"
    md_content += "| Model Name | Accuracy | Precision | Recall | F1 Score | Testing Time (s) |\n"
    md_content += "| :--- | :---: | :---: | :---: | :---: | :---: |\n"
    for r in benchmark_results:
        md_content += f"| **{r['Model Name']}** | {r['Accuracy'] * 100:.2f}% | {r['Precision'] * 100:.2f}% | {r['Recall'] * 100:.2f}% | {r['F1 Score']:.4f} | {r['Testing Time (s)']}s |\n"
        
    with open(os.path.join(RESULTS_DIR, 'base_models_summary.md'), 'w') as f:
        f.write(md_content)
        
    print(f"\nEvaluation summary saved to {os.path.join(RESULTS_DIR, 'base_models_summary.md')}")

if __name__ == '__main__':
    evaluate_base_models()
