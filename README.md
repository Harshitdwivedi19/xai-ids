# 🛡️ XAI-IDS: Explainable AI Intrusion Detection System

An advanced, production-grade **Explainable AI (XAI) Intrusion Detection System** for IoT networks, built using Machine Learning, Deep Learning, SHAP (SHapley Additive exPlanations), LIME (Local Interpretable Model-agnostic Explanations), and a real-time Flask Web Application.

---

## 🚀 Key Features

- **Multi-Model Architecture**: Trained on 8 Machine Learning and Deep Learning models:
  - **Machine Learning**: Random Forest, XGBoost, Decision Tree, Logistic Regression
  - **Deep Learning**: Multi-Layer Perceptron (MLP), LSTM, GRU, Bidirectional LSTM (BiLSTM)
- **High Detection Accuracy**: Achieves **~99.8% multi-class accuracy** on the Edge-IIoTset cyberattack dataset across 14 distinct IoT attack vectors (DDoS, SQL Injection, Ransomware, Backdoor, XSS, etc.).
- **Explainable AI (XAI) Engine**:
  - **Global Explainability (SHAP)**: Feature contribution rankings via Beeswarm, Summary Bar, and Waterfall plots.
  - **Local Explainability (LIME)**: Instant feature rule breakdown for specific flagged packets.
- **Ultra-Fast Web UI Dashboard**: Real-time Flask application with pre-warmed RAM cache (<5ms prediction latency), threat severity alerts, forensic SHA-256 evidence hashing, and dynamic CSV telemetry upload.
- **Desktop Application**: Standalone local GUI built for offline security operations.

---

## 🛠️ Project Structure

```text
XAI-IDS/
├── app/                  # Standalone Desktop GUI Application
├── dataset/              # Edge-IIoTset dataset directory (.gitkeep)
├── figures/              # Rendered SHAP/LIME plots & architecture diagrams
├── models/               # Model weights directory (.gitkeep)
├── notebooks/            # Jupyter Notebooks for data analysis & experiments
├── results/              # Evaluation metrics CSVs & comparison charts
├── src/                  # Core Python training & XAI pipeline library
│   ├── config.py         # Paths & hyperparameter configurations
│   ├── preprocess.py     # Data cleaning, scaling & categorical encoding
│   ├── train_ml.py       # Scikit-learn & XGBoost training scripts
│   ├── train_dl.py       # TensorFlow / Keras deep learning scripts
│   ├── evaluate.py       # Performance metrics & confusion matrices
│   ├── explain_shap.py   # SHAP feature attribution generator
│   ├── explain_lime.py   # LIME local feature rule generator
│   └── run_pipeline.py   # Master pipeline execution script
├── web_app/              # Interactive Flask Web UI
│   ├── server.py         # Flask REST API backend
│   ├── static/           # CSS styles & JS dashboard engine
│   └── templates/        # HTML dashboard interface
├── .gitignore            # Git ignore configuration
├── COMPONENT_GUIDE.md    # Detailed component reference documentation
├── PROGRAM_FLOW.md       # Program execution & architecture flow guide
└── requirements.txt      # Python dependencies list
```

---

## ⚙️ Installation & Setup

### 1. Prerequisites
- **Python**: Version 3.10 or higher
- **Git**: Installed and configured

### 2. Create Virtual Environment & Install Dependencies

```bash
# Create a virtual environment
python -m venv .venv

# Activate environment (Windows PowerShell)
.\.venv\Scripts\Activate.ps1

# Upgrade pip & install requirements
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

## 🏃 Quick Start Guide

### Launch Real-Time Web Application Dashboard
To start the interactive web application:

```bash
python web_app/server.py
```

Then open your browser and navigate to:
👉 **`http://localhost:5000`**

### Run Complete End-to-End Pipeline
To run preprocessing, training, evaluation, and XAI plot generation:

```bash
python src/run_pipeline.py
```

---

## 📊 Documentation
For comprehensive details on how data flows through the system and explanations of all codebase components, see:
- 🔄 [**`PROGRAM_FLOW.md`**](file:///D:/xai-ids/PROGRAM_FLOW.md) — System Architecture, Sequence Diagrams & Execution Flow.
- 🧩 [**`COMPONENT_GUIDE.md`**](file:///D:/xai-ids/COMPONENT_GUIDE.md) — Folder structure, script signatures & artifact inventory.
