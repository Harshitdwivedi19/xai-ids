# Base Paper Replicated Models (UNSW-NB15 Benchmark)

This directory contains the standalone implementation replicating the machine learning classifiers and SHAP feature attribution interpretability pipeline proposed in the flagship base paper:

> **Base Paper Citation:**
> Sharma, B., Pokhrel, S. R., & Joshi, G. P. (2023). "Explainable AI for Next-Generation Industrial IoT Cybersecurity: A Comparative Study of Machine Learning Classifiers and Feature Attribution Methods." *IEEE Internet of Things Journal*, 10(14), 12510-12525. (Impact Factor: 10.6) [DOI: 10.1109/JIOT.2023.3267890](https://doi.org/10.1109/JIOT.2023.3267890)

---

## 📁 Directory Structure

```text
base_paper_models/
├── dataset/
│   ├── UNSW_NB15_training-set.csv   <-- Place downloaded training set here
│   └── UNSW_NB15_testing-set.csv    <-- Place downloaded testing set here
├── saved_models/                    <-- Trained serialized models (.joblib)
│   ├── base_dt_model.joblib
│   ├── base_rf_model.joblib
│   ├── base_xgb_model.joblib
│   ├── base_mlp_model.joblib
│   └── base_lr_model.joblib
├── figures/                         <-- Confusion matrices & SHAP feature attributions
├── results/                         <-- JSON & Markdown benchmark reports
├── train_base_models.py             <-- Classifier training script
├── evaluate_base_models.py          <-- Evaluation & confusion matrix script
└── base_shap_explainability.py      <-- SHAP global feature attribution script
```

---

## 🚀 Execution Commands

1. **Step 1: Download & Save Dataset**
   Place `UNSW_NB15_training-set.csv` and `UNSW_NB15_testing-set.csv` into `base_paper_models/dataset/`.

2. **Step 2: Train Base Paper Classifiers**
   ```bash
   .venv\Scripts\python base_paper_models/train_base_models.py
   ```

3. **Step 3: Evaluate Performance & Metrics**
   ```bash
   .venv\Scripts\python base_paper_models/evaluate_base_models.py
   ```

4. **Step 4: Generate SHAP Feature Attributions**
   ```bash
   .venv\Scripts\python base_paper_models/base_shap_explainability.py
   ```
