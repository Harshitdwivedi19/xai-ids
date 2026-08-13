import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model

from src.preprocess import load_and_preprocess_ml
from src.evaluate import plot_multiclass_roc, plot_multiclass_pr

def adapt_input(X, model):
    """
    Dynamically adapt feature dimension and 2D/3D shape to match DL model input_shape.
    """
    input_shape = model.input_shape
    
    if len(input_shape) == 2:
        target_dim = input_shape[1]
        if X.shape[1] < target_dim:
            X_adapted = np.pad(X, ((0, 0), (0, target_dim - X.shape[1])))
        elif X.shape[1] > target_dim:
            X_adapted = X[:, :target_dim]
        else:
            X_adapted = X
        return X_adapted
        
    elif len(input_shape) == 3:
        dim1, dim2 = input_shape[1], input_shape[2]
        target_dim = dim1 if (dim1 is not None and dim1 > 1) else dim2
        
        if X.shape[1] < target_dim:
            X_feat = np.pad(X, ((0, 0), (0, target_dim - X.shape[1])))
        elif X.shape[1] > target_dim:
            X_feat = X[:, :target_dim]
        else:
            X_feat = X
            
        if dim1 == 1:
            return X_feat.reshape(-1, 1, X_feat.shape[1])
        else:
            return X_feat.reshape(-1, X_feat.shape[1], 1)
            
    return X

def evaluate_and_plot_dl():
    project_root = Path(__file__).resolve().parent.parent
    models_dir = project_root / "models"
    results_dir = project_root / "results"
    figures_dir = project_root / "figures"
    
    figures_dir.mkdir(exist_ok=True)
    (results_dir / "roc_curves").mkdir(exist_ok=True)

    csv_path = (
        project_root
        / "dataset"
        / "Edge-IIoTset dataset"
        / "Selected dataset for ML and DL"
        / "ML-EdgeIIoT-dataset.csv"
    )

    data = load_and_preprocess_ml(csv_path)
    X_test = data["X_test"]
    y_test = data["y_test"]
    class_names = data["class_names"]
    num_classes = len(class_names)

    dl_models_info = {
        "MLP": "mlp.keras",
        "LSTM": "lstm.keras",
        "GRU": "gru.keras",
        "BiLSTM": "bilstm.keras"
    }

    class DLWrapper:
        def __init__(self, model):
            self.model = model
        def predict_proba(self, X):
            X_adapted = adapt_input(X, self.model)
            return self.model.predict(X_adapted, batch_size=256, verbose=0)

    wrapped_models = {}
    for name, filename in dl_models_info.items():
        filepath = models_dir / filename
        if filepath.exists():
            print(f"Loading DL model: {name}")
            model = load_model(filepath)
            wrapped_models[name] = DLWrapper(model)

    if wrapped_models:
        plot_multiclass_roc(wrapped_models, X_test[:2000], y_test[:2000], num_classes, results_dir / "roc_curves" / "roc_dl.png")
        plot_multiclass_roc(wrapped_models, X_test[:2000], y_test[:2000], num_classes, figures_dir / "roc_dl.png")
        plot_multiclass_pr(wrapped_models, X_test[:2000], y_test[:2000], num_classes, figures_dir / "pr_dl.png")
        print("DL ROC and PR plots saved successfully.")

if __name__ == "__main__":
    evaluate_and_plot_dl()
