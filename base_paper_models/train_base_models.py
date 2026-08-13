import os
import sys
import time
import json
import joblib
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, MinMaxScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
try:
    from xgboost import XGBClassifier
    HAS_XGB = True
except ImportError:
    HAS_XGB = False

# Define directories
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_DIR = os.path.join(BASE_DIR, 'dataset')
SAVED_MODELS_DIR = os.path.join(BASE_DIR, 'saved_models')
RESULTS_DIR = os.path.join(BASE_DIR, 'results')
FIGURES_DIR = os.path.join(BASE_DIR, 'figures')

for d in [SAVED_MODELS_DIR, RESULTS_DIR, FIGURES_DIR]:
    os.makedirs(d, exist_ok=True)

def load_and_preprocess_unsw():
    train_path = os.path.join(DATASET_DIR, 'UNSW_NB15_training-set.csv')
    test_path = os.path.join(DATASET_DIR, 'UNSW_NB15_testing-set.csv')
    
    if not os.path.exists(train_path) or not os.path.exists(test_path):
        print(f"Error: Dataset files not found in {DATASET_DIR}!")
        print("Please place 'UNSW_NB15_training-set.csv' and 'UNSW_NB15_testing-set.csv' inside base_paper_models/dataset/")
        sys.exit(1)
        
    print("Loading UNSW-NB15 dataset...")
    df_train = pd.read_csv(train_path)
    df_test = pd.read_csv(test_path)
    
    # Drop ID column if present
    if 'id' in df_train.columns:
        df_train = df_train.drop(columns=['id'])
    if 'id' in df_test.columns:
        df_test = df_test.drop(columns=['id'])
        
    # Drop attack_cat if evaluating binary classification label, or encode attack_cat for multi-class
    target_col = 'label'  # Binary classification label as in base paper benchmark
    
    X_train = df_train.drop(columns=[target_col, 'attack_cat'], errors='ignore')
    y_train = df_train[target_col]
    
    X_test = df_test.drop(columns=[target_col, 'attack_cat'], errors='ignore')
    y_test = df_test[target_col]
    
    # Identify categorical columns and encode them
    cat_cols = X_train.select_dtypes(include=['object']).columns
    print(f"Encoding categorical features: {list(cat_cols)}")
    
    for col in cat_cols:
        le = LabelEncoder()
        # Combine unique values to avoid unseen labels
        combined = pd.concat([X_train[col], X_test[col]], axis=0).astype(str)
        le.fit(combined)
        X_train[col] = le.transform(X_train[col].astype(str))
        X_test[col] = le.transform(X_test[col].astype(str))
        
    # MinMax Normalization
    scaler = MinMaxScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Save scaler and feature names
    joblib.dump(scaler, os.path.join(SAVED_MODELS_DIR, 'scaler.joblib'))
    joblib.dump(list(X_train.columns), os.path.join(SAVED_MODELS_DIR, 'feature_names.joblib'))
    
    return X_train_scaled, y_train, X_test_scaled, y_test, list(X_train.columns)

def train_base_models():
    X_train, y_train, X_test, y_test, feature_names = load_and_preprocess_unsw()
    
    models = {
        'Decision Tree': DecisionTreeClassifier(random_state=42, criterion='gini'),
        'Random Forest': RandomForestClassifier(n_estimators=100, max_features='sqrt', random_state=42, n_jobs=-1),
        'Logistic Regression': LogisticRegression(C=1.0, max_iter=1000, random_state=42, solver='lbfgs'),
        'Multi-Layer Perceptron': MLPClassifier(hidden_layer_sizes=(128, 64), activation='relu', max_iter=200, random_state=42)
    }
    
    if HAS_XGB:
        models['XGBoost'] = XGBClassifier(n_estimators=100, learning_rate=0.1, random_state=42, n_jobs=-1)
        
    training_summary = {}
    
    print("\n--- Training Base Paper Classifiers on UNSW-NB15 ---")
    for name, model in models.items():
        print(f"Training {name}...")
        start_time = time.time()
        model.fit(X_train, y_train)
        train_time = round(time.time() - start_time, 4)
        
        # Save trained model
        safe_name = name.lower().replace(' ', '_')
        model_path = os.path.join(SAVED_MODELS_DIR, f'base_{safe_name}_model.joblib')
        joblib.dump(model, model_path)
        
        training_summary[name] = {
            'train_time_sec': train_time,
            'model_path': model_path
        }
        print(f"-> {name} trained in {train_time}s and saved to {model_path}")
        
    with open(os.path.join(RESULTS_DIR, 'training_summary.json'), 'w') as f:
        json.dump(training_summary, f, indent=4)
        
    print("\nAll base paper models successfully trained!")

if __name__ == '__main__':
    train_base_models()
