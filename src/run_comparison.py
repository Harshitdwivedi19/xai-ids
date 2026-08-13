import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def generate_comparison():
    project_root = Path(__file__).resolve().parent.parent
    results_dir = project_root / "results"
    figures_dir = project_root / "figures"
    figures_dir.mkdir(exist_ok=True)

    ml_path = results_dir / "ml_results.csv"
    dl_path = results_dir / "dl_results.csv"

    if not ml_path.exists():
        print(f"ML results file {ml_path} not found!")
        return None

    if not dl_path.exists():
        print(f"DL results file {dl_path} not found!")
        return None

    ml_df = pd.read_csv(ml_path)
    dl_df = pd.read_csv(dl_path)

    ml_df["Category"] = "Machine Learning"
    dl_df["Category"] = "Deep Learning"

    # Merge
    comparison_df = pd.concat([ml_df, dl_df], ignore_index=True)

    # Sort by F1 Score descending
    comparison_df = comparison_df.sort_values(by="F1 Score", ascending=False).reset_index(drop=True)

    # Reorder columns
    cols = ["Model", "Category", "Accuracy", "Precision", "Recall", "F1 Score", "Training Time", "Testing Time"]
    comparison_df = comparison_df[cols]

    # Save to comparison.csv
    out_csv = results_dir / "comparison.csv"
    comparison_df.to_csv(out_csv, index=False)
    print(f"Saved merged comparison table to {out_csv}")

    # Plot 1: Accuracy & F1 Score Comparison Bar Chart
    plt.figure(figsize=(12, 6))
    x = np.arange(len(comparison_df))
    width = 0.35

    fig, ax = plt.subplots(figsize=(12, 6))
    rects1 = ax.bar(x - width/2, comparison_df["Accuracy"], width, label="Accuracy", color="#2b5c8f")
    rects2 = ax.bar(x + width/2, comparison_df["F1 Score"], width, label="F1 Score", color="#d95f02")

    ax.set_ylabel("Score (0.0 - 1.0)", fontsize=12)
    ax.set_title("Machine Learning vs. Deep Learning Model Performance", fontsize=14, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(comparison_df["Model"], rotation=30, ha="right", fontsize=10)
    ax.set_ylim(0.8, 1.02)
    ax.legend(fontsize=11)
    ax.grid(axis="y", linestyle="--", alpha=0.5)

    for rect in rects1:
        height = rect.get_height()
        ax.annotate(f"{height:.4f}",
                    xy=(rect.get_x() + rect.get_width() / 2, height),
                    xytext=(0, 3), textcoords="offset points",
                    ha="center", va="bottom", fontsize=8, rotation=90)
    for rect in rects2:
        height = rect.get_height()
        ax.annotate(f"{height:.4f}",
                    xy=(rect.get_x() + rect.get_width() / 2, height),
                    xytext=(0, 3), textcoords="offset points",
                    ha="center", va="bottom", fontsize=8, rotation=90)

    plt.tight_layout()
    plt.savefig(figures_dir / "model_comparison.png", dpi=300)
    plt.savefig(results_dir / "model_comparison.png", dpi=300)
    plt.close()
    print(f"Saved model comparison plot to {figures_dir / 'model_comparison.png'}")

    # Plot 2: Training and Testing Latency (Log Scale)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    ax1.barh(comparison_df["Model"], comparison_df["Training Time"], color="#1b9e77")
    ax1.set_xscale("log")
    ax1.set_xlabel("Training Time (seconds - log scale)", fontsize=11)
    ax1.set_title("Model Training Time", fontsize=13, fontweight="bold")
    ax1.grid(axis="x", linestyle="--", alpha=0.5)

    ax2.barh(comparison_df["Model"], comparison_df["Testing Time"], color="#7570b3")
    ax2.set_xscale("log")
    ax2.set_xlabel("Testing Time (seconds - log scale)", fontsize=11)
    ax2.set_title("Model Inference / Testing Time", fontsize=13, fontweight="bold")
    ax2.grid(axis="x", linestyle="--", alpha=0.5)

    plt.tight_layout()
    plt.savefig(figures_dir / "execution_time_comparison.png", dpi=300)
    plt.savefig(results_dir / "execution_time_comparison.png", dpi=300)
    plt.close()
    print(f"Saved latency plot to {figures_dir / 'execution_time_comparison.png'}")

    return comparison_df

if __name__ == "__main__":
    generate_comparison()
