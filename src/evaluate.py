import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report, roc_curve, auc, precision_recall_curve
)
from sklearn.preprocessing import label_binarize

def evaluate_model(model, X_train, X_test, y_train, y_test, model_name="Model"):
    """
    Train and evaluate a classifier.
    """
    print(f"Training {model_name}...")
    start_train = time.time()
    model.fit(X_train, y_train)
    train_time = time.time() - start_train

    print(f"Testing {model_name}...")
    start_test = time.time()
    y_pred = model.predict(X_test)
    test_time = time.time() - start_test

    acc = accuracy_score(y_test, y_pred)
    prec = precision_score(y_test, y_pred, average="weighted", zero_division=0)
    rec = recall_score(y_test, y_pred, average="weighted", zero_division=0)
    f1 = f1_score(y_test, y_pred, average="weighted", zero_division=0)

    print(f"[{model_name}] Accuracy: {acc:.4f} | Precision: {prec:.4f} | Recall: {rec:.4f} | F1: {f1:.4f}")

    return {
        "Model": model_name,
        "Accuracy": acc,
        "Precision": prec,
        "Recall": rec,
        "F1 Score": f1,
        "Training Time": train_time,
        "Testing Time": test_time,
        "Model Object": model
    }

def plot_multiclass_roc(models_dict, X_test, y_test, num_classes, save_path):
    """
    Plot ROC curves for multi-class classifiers.
    """
    plt.figure(figsize=(10, 7))
    y_test_bin = label_binarize(y_test, classes=list(range(num_classes)))

    for name, model in models_dict.items():
        if hasattr(model, "predict_proba"):
            y_score = model.predict_proba(X_test)
        elif hasattr(model, "decision_function"):
            y_score = model.decision_function(X_test)
        else:
            continue

        # Micro-average ROC
        fpr, tpr, _ = roc_curve(y_test_bin.ravel(), y_score.ravel())
        roc_auc = auc(fpr, tpr)
        plt.plot(fpr, tpr, label=f"{name} (AUC = {roc_auc:.4f})", linewidth=2)

    plt.plot([0, 1], [0, 1], 'k--', linewidth=1.5)
    plt.xlim([0.0, 1.0])
    plt.ylim([0.0, 1.05])
    plt.xlabel("False Positive Rate", fontsize=12)
    plt.ylabel("True Positive Rate", fontsize=12)
    plt.title("Multi-Class Receiver Operating Characteristic (ROC) Curves", fontsize=14)
    plt.legend(loc="lower right", fontsize=10)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close()
    print(f"Saved ROC plot to {save_path}")

def plot_multiclass_pr(models_dict, X_test, y_test, num_classes, save_path):
    """
    Plot Precision-Recall curves.
    """
    plt.figure(figsize=(10, 7))
    y_test_bin = label_binarize(y_test, classes=list(range(num_classes)))

    for name, model in models_dict.items():
        if hasattr(model, "predict_proba"):
            y_score = model.predict_proba(X_test)
        else:
            continue

        precision, recall, _ = precision_recall_curve(y_test_bin.ravel(), y_score.ravel())
        plt.plot(recall, precision, label=f"{name}", linewidth=2)

    plt.xlabel("Recall", fontsize=12)
    plt.ylabel("Precision", fontsize=12)
    plt.title("Precision-Recall Curves", fontsize=14)
    plt.legend(loc="lower left", fontsize=10)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close()
    print(f"Saved PR plot to {save_path}")
