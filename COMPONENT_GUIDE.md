# 🧩 Component Reference Guide (XAI-IDS)

This reference guide details every folder, source file, model artifact, paper document, and component within the **XAI-IDS (Explainable AI Intrusion Detection System)** project repository.

---

## 📁 Directory Structure Overview

```text
D:\XAI-IDS
├── 📁 app/                           # Custom Desktop / GUI Application
├── 📁 base_paper_models/             # Baseline benchmark models for research comparison
├── 📁 dataset/                       # Edge-IIoTset IoT security telemetry dataset
├── 📁 figures/                       # Rendered XAI plots, architecture block diagrams, & metrics
├── 📁 IEEE-conference-template-062824/ # Official IEEE Conference LaTeX template files
├── 📁 IEEEtranBST2/                  # IEEE BibTeX bibliography styling templates
├── 📁 models/                        # Pre-trained ML (.pkl) & DL (.keras) model binary weights
├── 📁 notebooks/                     # Jupyter Notebooks for interactive experiments
├── 📁 paper/                         # IEEE Research Paper LaTeX & Markdown sources
├── 📁 results/                       # CSV metrics, SHAP/LIME plots, and comparison summaries
├── 📁 src/                           # Core Python source code library & training pipeline
├── 📁 web_app/                       # Ultra-Fast Flask Web UI dashboard
├── 📄 .gitignore                     # Production Git ignore rules
├── 📄 findings_summary.txt           # Text summary of key experimental research findings
├── 📄 main.py                        # Top-level CLI entry point
├── 📄 PROGRAM_FLOW.md                # System execution flow documentation
├── 📄 PROJECT_SUMMARY.md             # Complete project overview & technical documentation
├── 📄 requirements.txt               # Complete Python package dependency list
└── 📄 thesis.md                      # Comprehensive academic thesis documentation
```

---

## ⚙️ Component Details by Module

### 1. `src/` — Core Pipeline & Source Library
Contains the modular backend python scripts responsible for data preprocessing, training, evaluation, and XAI explainability.

| File | Purpose / Functional Responsibilities | Key Symbols / Functions |
| :--- | :--- | :--- |
| [`src/preprocess.py`](file:///D:/xai-ids/src/preprocess.py) | Dataset cleaning, high-cardinality feature drop, categorical label encoding, missing value imputation, and standardization scaling. | `load_and_preprocess_ml()`, `DROP_COLUMNS` |
| [`src/train_ml.py`](file:///D:/xai-ids/src/train_ml.py) | Trains multi-class Machine Learning models (Random Forest, XGBoost, Decision Tree, Logistic Regression) and exports weights. | `train_all_ml_models()`, `train_rf()`, `train_xgb()` |
| [`src/train_dl.py`](file:///D:/xai-ids/src/train_dl.py) | Builds, trains, and exports Keras Deep Learning models (MLP, LSTM, GRU, BiLSTM) with sequential 3D array adaptation. | `build_mlp()`, `build_lstm()`, `build_bilstm()`, `adapt_input()` |
| [`src/evaluate.py`](file:///D:/xai-ids/src/evaluate.py) | Evaluates trained models on test dataset, computes Accuracy, Precision, Recall, F1-score, Log-Loss, and inference execution latency. | `evaluate_all_models()`, `plot_confusion_matrix()` |
| [`src/run_comparison.py`](file:///D:/xai-ids/src/run_comparison.py) | Aggregates all model evaluation scores, generates comparative bar charts (`model_comparison.png`), and writes `results/comparison.csv`. | `compare_models()`, `plot_comparison_metrics()` |
| [`src/explain_shap.py`](file:///D:/xai-ids/src/explain_shap.py) | Computes global & local feature attributions using SHAP TreeExplainer & KernelExplainer. Outputs Summary Bar, Beeswarm, & Waterfall plots. | `explain_with_shap()`, `generate_shap_summary()` |
| [`src/explain_lime.py`](file:///D:/xai-ids/src/explain_lime.py) | Generates Local Interpretable Model-agnostic Explanations (LIME) rule breakdown plots for specific cyberattack telemetry vectors. | `explain_with_lime()`, `explain_instance()` |
| [`src/explain_all_models.py`](file:///D:/xai-ids/src/explain_all_models.py) | Batch runner script that executes SHAP and LIME attribution generation across all 8 models simultaneously. | `main()`, `run_all_explainers()` |
| [`src/generate_diagrams.py`](file:///D:/xai-ids/src/generate_diagrams.py) | Programmatically generates system architecture block diagrams, XAI framework flowcharts, and neural net layer visualizations using Matplotlib. | `generate_all_diagrams()`, `plot_architecture()` |
| [`src/run_pipeline.py`](file:///D:/xai-ids/src/run_pipeline.py) | Master pipeline runner executing preprocessing -> ML training -> DL training -> evaluation -> XAI generation in one command. | Master orchestrator |
| [`src/data_loader.py`](file:///D:/xai-ids/src/data_loader.py) | Helper utility for dataset path verification and raw pandas CSV loading. | `load_raw_data()` |
| [`src/config.py`](file:///D:/xai-ids/src/config.py) | Centralized directory paths, hyperparameters, random seeds, and global constants. | `PROJECT_ROOT`, `RANDOM_STATE` |

---

### 2. `web_app/` — Interactive Flask Security Dashboard
Provides a real-time web application for security analysts to inspect network telemetry, perform intrusion detection, analyze XAI feature evidence, and upload custom PCAP CSVs.

| File / Subfolder | Purpose / Functional Responsibilities |
| :--- | :--- |
| [`web_app/server.py`](file:///D:/xai-ids/web_app/server.py) | Flask REST API backend with pre-warmed RAM cache (<5ms prediction response), custom CSV upload parsing, SHA-256 evidence hashing, and static figure serving. |
| [`web_app/templates/index.html`](file:///D:/xai-ids/web_app/templates/index.html) | Single-page UI interface containing model selectors, live attack alert indicators, XAI SHAP/LIME tabs, forensic evidence cards, and model comparison charts. |
| [`web_app/static/js/app.js`](file:///D:/xai-ids/web_app/static/js/app.js) | Dynamic frontend logic handling AJAX API requests, Chart.js metric rendering, preset attack vector selection, CSV drag-and-drop file processing, and tab switching. |
| [`web_app/static/css/style.css`](file:///D:/xai-ids/web_app/static/css/style.css) | Custom dark-mode styling featuring glassmorphism cards, glowing status badges, responsive grid layouts, and smooth transition micro-animations. |

---

### 3. `models/` — Pre-trained Model Weights
Stores serialized machine learning models and compiled Keras neural network architectures.

| Model File | Type | Algorithm Description |
| :--- | :--- | :--- |
| `models/random_forest.pkl` | ML (Scikit-Learn) | Ensemble of 100 decision trees. Highest overall accuracy (~99.8%) and robust multi-class detection. |
| `models/xgboost.pkl` | ML (XGBoost) | Gradient-boosted decision trees optimized for high speed and tabular data efficiency. |
| `models/decision_tree.pkl` | ML (Scikit-Learn) | Fast, highly interpretable single decision tree baseline. |
| `models/logistic_regression.pkl` | ML (Scikit-Learn) | Linear multi-class baseline classifier using L2 regularization. |
| `models/mlp.keras` | DL (Keras/TensorFlow) | Multi-Layer Perceptron neural network with Dense, BatchNorm, and Dropout layers. |
| `models/lstm.keras` | DL (Keras/TensorFlow) | Long Short-Term Memory recurrent neural network capturing temporal feature dependencies. |
| `models/gru.keras` | DL (Keras/TensorFlow) | Gated Recurrent Unit architecture providing fast sequential modeling with lower memory footprint. |
| `models/bilstm.keras` | DL (Keras/TensorFlow) | Bidirectional LSTM capturing both forward and backward temporal feature contexts in network packets. |

---

### 4. `app/` — Desktop Application Module
Contains a standalone Python GUI interface for running local inference and testing attack scenarios without a web browser.

| File | Purpose |
| :--- | :--- |
| [`app/main.py`](file:///D:/xai-ids/app/main.py) | Application entry point and window layout manager. |
| [`app/predictor.py`](file:///D:/xai-ids/app/predictor.py) | Prediction engine wrapper bridging model weights with GUI events. |
| [`app/ui_components.py`](file:///D:/xai-ids/app/ui_components.py) | Modular UI widget definitions, threat gauge rendering, and chart canvas components. |

---

### 5. `paper/` & `base_paper_models/` — Academic Research & Paper Sources
Contains IEEE conference papers, review paper LaTeX files, and comparative baseline experiments used for benchmarking against existing research literature.

| Path | Purpose |
| :--- | :--- |
| [`paper/IEEE_XAI_IoT_IDS_Paper.tex`](file:///D:/xai-ids/paper/IEEE_XAI_IoT_IDS_Paper.tex) | Complete IEEE format LaTeX source for the XAI-IDS research paper. |
| [`paper/paper.md`](file:///D:/xai-ids/paper/paper.md) | Markdown formatted draft of the research paper. |
| [`paper/references.bib`](file:///D:/xai-ids/paper/references.bib) | BibTeX database containing academic literature citations. |
| [`paper/review_paper_sem3/`](file:///D:/xai-ids/paper/review_paper_sem3/) | Literature review paper LaTeX files, BibTeX references, and image generation prompts. |
| [`base_paper_models/`](file:///D:/xai-ids/base_paper_models/) | Benchmark scripts (`train_base_models.py`, `evaluate_base_models.py`) reproducing base paper results for direct performance comparison. |

---

### 6. `notebooks/` — Interactive Jupyter Notebooks
Provides interactive Python notebooks for data exploration, preprocessing experimentation, and XAI plot visualization.

| Notebook | Focus Area |
| :--- | :--- |
| `02_ML_PREPROCESSING.ipynb` | Exploratory data analysis (EDA), feature correlation analysis, and ML data scaling. |
| `03_Comparison_and_XAI.ipynb` | Model comparison analytics and initial SHAP attribution tests. |
| `04_Complete_XAI_SHAP_and_LIME.ipynb` | Deep-dive SHAP Beeswarm & LIME local feature rule generation. |
| `05_DL_PREPROCESSING.ipynb` | Sequential 3D tensor reshaping and Deep Learning pipeline design. |
| `08_Comp_Analysis.ipynb` | Final comparative analysis between traditional ML and deep learning architectures. |

---

### 7. `dataset/` — Edge-IIoTset Security Telemetry
Contains the benchmark IoT network dataset (`ML-EdgeIIoT-dataset.csv`) comprising 14 IoT attack classes (DDoS UDP/ICMP/TCP/HTTP, SQL Injection, Ransomware, Backdoor, XSS, Vulnerability Scanners, etc.) and benign normal traffic.

---

### 8. `results/` & `figures/` — Artifacts & Visualizations
- **`results/`**: Holds exported CSV comparison tables (`comparison.csv`), SHAP feature ranking matrices (`shap_feature_importance.csv`), LIME rules (`lime_feature_rules.csv`), and model metrics.
- **`figures/`**: Holds ready-to-publish high-resolution charts (`shap_*_beeswarm.png`, `shap_*_bar.png`, `roc_ml.png`, `roc_dl.png`, `execution_time_comparison.png`, `preprocessing_pipeline_flowchart.png`, `xai_framework_block_diagram.png`).
