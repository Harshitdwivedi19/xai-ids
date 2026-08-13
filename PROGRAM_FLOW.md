# 🔄 Program Execution Flow Guide (XAI-IDS)

This document provides a detailed end-to-end walkthrough of how data, control, and computational logic flow through the **XAI-IDS (Explainable AI Intrusion Detection System)** project.

---

## 🗺️ High-Level System Architecture Flow

```mermaid
flowchart TD
    A[Raw Edge-IIoTset CSV Dataset] --> B[Data Preprocessing & Scaling]
    B --> C1[Machine Learning Pipeline]
    B --> C2[Deep Learning Pipeline]
    
    C1 --> D1[Train ML Models: RF, XGB, DT, LR]
    C2 --> D2[Train DL Models: MLP, LSTM, GRU, BiLSTM]
    
    D1 --> E1[ML Model Weights .pkl]
    D2 --> E2[DL Model Weights .keras]
    
    E1 --> F[Model Evaluation & Metrics Generation]
    E2 --> F
    
    E1 --> G[XAI Explainability Engine]
    E2 --> G
    
    G --> H1[SHAP Plots: Summary, Beeswarm, Waterfall]
    G --> H2[LIME Local Feature Rule Plots]
    
    E1 --> I[Real-Time Web & Streamlit App]
    E2 --> I
    H1 --> I
    H2 --> I
    I --> J[User / Security Analyst Interface]
```

---

## 🚀 Step-by-Step Program Execution Workflows

### Flow 1: Data Pipeline & Preprocessing Execution
**Primary Module**: [`src/preprocess.py`](file:///D:/xai-ids/src/preprocess.py) / [`notebooks/02_ML_PREPROCESSING.ipynb`](file:///D:/xai-ids/notebooks/02_ML_PREPROCESSING.ipynb)

```mermaid
sequenceDiagram
    autonumber
    participant Dataset as Edge-IIoTset CSV
    participant Preprocess as src/preprocess.py
    participant Scaler as StandardScaler & LabelEncoder
    participant Output as Train/Test Arrays

    Dataset->>Preprocess: Read raw CSV telemetry rows
    Preprocess->>Preprocess: Drop high-cardinality & static columns (frame.time, ip.src, etc.)
    Preprocess->>Preprocess: Clean categorical strings & sanitize missing values/NaNs
    Preprocess->>Scaler: Encode categorical features & target classes (Attack_type)
    Scaler->>Preprocess: Return encoded arrays
    Preprocess->>Preprocess: Train-Test Split (80% Train / 20% Test)
    Preprocess->>Scaler: Fit & Transform features using StandardScaler
    Preprocess->>Output: Return X_train, X_test, y_train, y_test, scaler, encoders
```

1. **Dataset Loading**: Reads `dataset/Edge-IIoTset dataset/Selected dataset for ML and DL/ML-EdgeIIoT-dataset.csv`.
2. **Column Dropping**: Eliminates non-generalizable network identifiers (`frame.time`, `ip.src`, `ip.dst`, `arp.src.proto_ipv4`, etc.).
3. **Categorical Encoding**: Maps 15 class labels (Normal + 14 Cyberattack types like `DDoS_UDP`, `SQL_injection`, `Ransomware`) to numeric class IDs (`0` to `14`).
4. **Feature Normalization**: Standardizes non-uniform features via `StandardScaler`.
5. **Data Splitting**: Splitting dataset stratified into 80% training set and 20% validation/testing set.

---

### Flow 2: Model Training & Weights Generation

#### A. Machine Learning Pipeline
**Primary Module**: [`src/train_ml.py`](file:///D:/xai-ids/src/train_ml.py)

```mermaid
flowchart LR
    A[Preprocessed Data] --> B[Random Forest Classifier]
    A --> C[XGBoost Classifier]
    A --> D[Decision Tree Classifier]
    A --> E[Logistic Regression]
    
    B --> F1[models/random_forest.pkl]
    C --> F2[models/xgboost.pkl]
    D --> F3[models/decision_tree.pkl]
    E --> F4[models/logistic_regression.pkl]
```

1. Trains ensemble models using multi-threaded CPU execution.
2. Computes cross-validated accuracy, precision, recall, and F1-score.
3. Saves binary model weights to `models/*.pkl` using `joblib`.

#### B. Deep Learning Pipeline
**Primary Module**: [`src/train_dl.py`](file:///D:/xai-ids/src/train_dl.py)

```mermaid
flowchart LR
    A[Preprocessed Feature Vectors] --> B[Reshape Array for Sequential Input]
    B --> C1[MLP Architecture]
    B --> C2[LSTM Architecture]
    B --> C3[GRU Architecture]
    B --> C4[BiLSTM Architecture]
    
    C1 --> D1[models/mlp.keras]
    C2 --> D2[models/lstm.keras]
    C3 --> D3[models/gru.keras]
    C4 --> D4[models/bilstm.keras]
```

1. **Input Reshaping**: `adapt_input()` reshapes 2D feature matrices `(samples, features)` into 3D sequential tensors `(samples, timesteps, features)` required by recurrent architectures (`LSTM`, `GRU`, `BiLSTM`).
2. **Loss Function**: `sparse_categorical_crossentropy` for multi-class classification.
3. **Optimizer**: Adam optimizer with dynamic learning rate reduction on plateau.
4. **Model Export**: Models saved as native `.keras` HDF5 format files.

---

### Flow 3: Model Evaluation & Performance Analytics
**Primary Module**: [`src/evaluate.py`](file:///D:/xai-ids/src/evaluate.py) & [`src/run_comparison.py`](file:///D:/xai-ids/run_comparison.py)

```mermaid
sequenceDiagram
    autonumber
    participant Evaluator as src/evaluate.py
    participant Models as Saved Model Files
    participant Results as results/ & figures/

    Evaluator->>Models: Load .pkl and .keras models
    Evaluator->>Models: Execute batch prediction on test dataset
    Models-->>Evaluator: Return prediction probabilities
    Evaluator->>Results: Generate Confusion Matrices (CM)
    Evaluator->>Results: Generate Receiver Operating Characteristic (ROC) curves
    Evaluator->>Results: Generate Precision-Recall (PR) curves
    Evaluator->>Results: Write results/comparison.csv & results/model_comparison.png
```

---

### Flow 4: Explainable AI (XAI) Feature Attribution Flow
**Primary Modules**: [`src/explain_shap.py`](file:///D:/xai-ids/src/explain_shap.py), [`src/explain_lime.py`](file:///D:/xai-ids/src/explain_lime.py), [`src/explain_all_models.py`](file:///D:/xai-ids/src/explain_all_models.py)

```mermaid
flowchart TD
    A[Test Instances] --> B{Choose Explainer}
    
    B -->|Global Attribution| C[SHAP TreeExplainer / KernelExplainer]
    B -->|Local Rule Attribution| D[LIME TabularExplainer]
    
    C --> C1["Compute Shapley Values \(\phi_i\)"]
    C1 --> C2[Generate Summary Bar Plot]
    C1 --> C3[Generate Beeswarm Distribution Plot]
    C1 --> C4[Generate Single-Sample Waterfall Plot]
    
    D --> D1[Perturb Instance Features & Sample Neighborhood]
    D1 --> D2[Fit Local Linear Surrogate Model]
    D2 --> D3[Generate LIME Feature Impact Rules Plot]
    
    C2 --> E[Save to figures/ & results/shap_plots/]
    C3 --> E
    C4 --> E
    D3 --> F[Save to figures/ & results/lime_plots/]
```

1. **SHAP (SHapley Additive exPlanations)**:
   - Uses cooperative game theory to calculate exact marginal contribution $\phi_i$ of each packet feature to the intrusion alert score.
   - Generates Beeswarm, Summary Bar, and Waterfall breakdown plots per model.
2. **LIME (Local Interpretable Model-agnostic Explanations)**:
   - Samples feature perturbations around a specific attack packet.
   - Fits a local linear surrogate model to explain *why* a specific attack was flagged (e.g. `udp.stream > 0.45`).

---

### Flow 5: Web UI Real-Time Inference & Explainability Flow
**Primary Module**: [`web_app/server.py`](file:///D:/xai-ids/web_app/server.py) / [`web_app/static/js/app.js`](file:///D:/xai-ids/web_app/static/js/app.js)

```mermaid
sequenceDiagram
    autonumber
    participant Browser as Web Browser (app.js)
    participant Flask as Flask Server (server.py)
    participant RAMCache as Memory Cache (Models & Dataset)
    participant Response as JSON Payload

    Browser->>Flask: POST /api/predict { model_name, sample_idx }
    Flask->>RAMCache: Fetch pre-loaded model & test vector
    RAMCache-->>Flask: Return vector & loaded model instance
    Flask->>RAMCache: Execute prediction (predict_proba / predict)
    Flask->>Flask: Calculate latency in ms
    Flask->>Flask: Compute SHA-256 telemetry verification hash
    Flask->>Flask: Extract top feature deviations vs benign baseline
    Flask->>Response: Package predicted class, confidence, evidence & XAI plot URLs
    Response-->>Browser: Render threat alert, mitigation instructions, XAI charts
```

---

## ⏱️ Execution Commands Overview

| Workflow Stage | Execution Command | Output File |
| :--- | :--- | :--- |
| **Complete End-to-End Pipeline** | `python src/run_pipeline.py` | Full pipeline execution |
| **Train ML Models** | `python src/train_ml.py` | `models/*.pkl` |
| **Train DL Models** | `python src/train_dl.py` | `models/*.keras` |
| **Generate Model Evaluation** | `python src/run_comparison.py` | `results/comparison.csv`, `figures/*.png` |
| **Generate All XAI Plots** | `python src/explain_all_models.py` | `figures/shap_*`, `figures/lime_*` |
| **Launch Interactive Web UI** | `python web_app/server.py` | `http://localhost:5000` |
| **Launch Desktop App** | `python app/main.py` | Custom desktop GUI window |
