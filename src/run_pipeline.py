import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.train_ml import run_ml_pipeline
from src.train_dl import evaluate_and_plot_dl
from src.run_comparison import generate_comparison
from src.explain_shap import run_shap_analysis

def main():
    print("=" * 60)
    print("Step 1: Running ML Pipeline (Training & Model Serialization)")
    print("=" * 60)
    run_ml_pipeline()

    print("=" * 60)
    print("Step 2: Evaluating DL Models & Plotting DL Curves")
    print("=" * 60)
    evaluate_and_plot_dl()

    print("=" * 60)
    print("Step 3: Generating Merged Comparison Table & Visualizations")
    print("=" * 60)
    generate_comparison()

    print("=" * 60)
    print("Step 4: Computing SHAP Explainability across ML & DL Models")
    print("=" * 60)
    run_shap_analysis()

    print("=" * 60)
    print("SUCCESS: Pipeline Completed! All models, results, figures, and SHAP plots are saved.")
    print("=" * 60)

if __name__ == "__main__":
    main()
