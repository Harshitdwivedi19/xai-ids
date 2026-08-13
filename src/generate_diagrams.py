import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Ensure figures directory exists
os.makedirs("figures", exist_ok=True)

plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 9

def create_preprocessing_flowchart():
    """Figure 1: Preprocessing Pipeline Flowchart"""
    fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
    ax.axis('off')
    
    boxes = [
        ("Raw Edge-IIoTset CSV\n(157,800 records, 63 features)", 0.5, 0.9, "#334155"),
        ("Duplicate & Null Value Sanitization\n(156,986 clean records remaining)", 0.5, 0.73, "#1e293b"),
        ("Target Leakage Sanitization\n(Drop 11 attributes: frame.time, ip.src_host, ip.dst_host, etc.)", 0.5, 0.56, "#0f172a"),
        ("Categorical Encoding & Feature Normalization\n(LabelEncoder for string attributes + MinMaxScaler to [0,1])", 0.5, 0.39, "#1e293b"),
        ("Stratified 80/20 Dataset Partitioning\n(Train: 125,588 records | Test: 31,398 records)", 0.5, 0.22, "#0284c7")
    ]
    
    for text, x, y, bg_color in boxes:
        rect = patches.FancyBboxPatch((x - 0.38, y - 0.05), 0.76, 0.09,
                                     boxstyle="round,pad=0.02",
                                     fc=bg_color, ec="#38bdf8", lw=1.5)
        ax.add_patch(rect)
        ax.text(x, y, text, ha='center', va='center', color='white', weight='bold', fontsize=9.5)
    
    # Arrows
    arrow_ys = [(0.85, 0.775), (0.68, 0.605), (0.51, 0.435), (0.34, 0.265)]
    for y_start, y_end in arrow_ys:
        ax.annotate('', xy=(0.5, y_end), xytext=(0.5, y_start),
                    arrowprops=dict(arrowstyle="->", color="#38bdf8", lw=2, mutation_scale=15))
        
    plt.title("Figure 1: Edge-IIoTset Data Cleaning & Preprocessing Pipeline", fontsize=12, weight='bold', pad=15)
    plt.tight_layout()
    output_path = os.path.join("figures", "preprocessing_pipeline_flowchart.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Saved: {output_path}")

def create_system_architecture_diagram():
    """Figure 2: End-to-End System Architecture Block Diagram"""
    fig, ax = plt.subplots(figsize=(12, 6.5), dpi=300)
    ax.axis('off')
    
    modules = [
        ("IIoT Network Sensors\n& Telemetry Feeds", 0.1, 0.7, "#1e293b", "#38bdf8"),
        ("Data Sanitization &\nMinMax Scaling", 0.3, 0.7, "#1e293b", "#38bdf8"),
        ("8-Model AI Classification Engine\n(4 ML + 4 DL Classifiers)", 0.5, 0.7, "#0f172a", "#818cf8"),
        ("Dual-Perspective XAI Engine\n(SHAP & LIME Interpreters)", 0.7, 0.7, "#1e293b", "#38bdf8"),
        ("Sub-5ms Operations UI &\nFirewall Rule Synthesizer", 0.9, 0.7, "#0284c7", "#38bdf8")
    ]
    
    for text, x, y, bg_color, border_color in modules:
        rect = patches.FancyBboxPatch((x - 0.08, y - 0.12), 0.16, 0.24,
                                     boxstyle="round,pad=0.02",
                                     fc=bg_color, ec=border_color, lw=2)
        ax.add_patch(rect)
        ax.text(x, y, text, ha='center', va='center', color='white', weight='bold', fontsize=8.5)
        
    # Main Horizontal Flow Arrows
    arrows = [(0.18, 0.22), (0.38, 0.42), (0.58, 0.62), (0.78, 0.82)]
    for x1, x2 in arrows:
        ax.annotate('', xy=(x2, 0.7), xytext=(x1, 0.7),
                    arrowprops=dict(arrowstyle="->", color="#38bdf8", lw=2, mutation_scale=15))
        
    # Feedback / Active Firewall Action Loop
    ax.annotate('', xy=(0.1, 0.4), xytext=(0.9, 0.4),
                arrowprops=dict(arrowstyle="->", color="#ef4444", lw=2, linestyle='--', mutation_scale=15))
    ax.text(0.5, 0.36, "Active Threat Countermeasure (Automated Linux iptables Firewall Drop Rules)", 
            ha='center', va='center', color='#ef4444', weight='bold', fontsize=9)
            
    plt.title("Figure 2: End-to-End Explainable AI Intrusion Detection & Mitigation Architecture", fontsize=12, weight='bold', pad=15)
    plt.tight_layout()
    output_path = os.path.join("figures", "system_architecture_block_diagram.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Saved: {output_path}")

def create_model_architecture_diagram():
    """Figure 3: AI Model Classification & Tensor Shape Adaptation Diagram"""
    fig, ax = plt.subplots(figsize=(11, 6), dpi=300)
    ax.axis('off')
    
    # Input Vector
    rect_in = patches.FancyBboxPatch((0.05, 0.4), 0.18, 0.3, boxstyle="round,pad=0.02", fc="#1e293b", ec="#38bdf8", lw=1.5)
    ax.add_patch(rect_in)
    ax.text(0.14, 0.55, "Processed Packet Vector\nX_scaled: (batch, 50)", ha='center', va='center', color='white', weight='bold', fontsize=8.5)
    
    # Shape Adapter
    rect_adapt = patches.FancyBboxPatch((0.32, 0.4), 0.18, 0.3, boxstyle="round,pad=0.02", fc="#0f172a", ec="#818cf8", lw=1.5)
    ax.add_patch(rect_adapt)
    ax.text(0.41, 0.55, "adapt_dl_input()\nPads Feature 51 & Reshapes\n2D (b, 51) / 3D (b, 51, 1)", ha='center', va='center', color='white', weight='bold', fontsize=8)
    
    # ML Models Box
    rect_ml = patches.FancyBboxPatch((0.6, 0.58), 0.35, 0.28, boxstyle="round,pad=0.02", fc="#1e293b", ec="#10b981", lw=1.5)
    ax.add_patch(rect_ml)
    ax.text(0.775, 0.72, "4 Machine Learning Models\n• Logistic Regression  • Decision Tree\n• Random Forest  • XGBoost Classifier", ha='center', va='center', color='white', weight='bold', fontsize=8)
    
    # DL Models Box
    rect_dl = patches.FancyBboxPatch((0.6, 0.14), 0.35, 0.32, boxstyle="round,pad=0.02", fc="#1e293b", ec="#f59e0b", lw=1.5)
    ax.add_patch(rect_dl)
    ax.text(0.775, 0.3, "4 Deep Learning Architectures\n• Multi-Layer Perceptron (MLP)\n• Long Short-Term Memory (LSTM)\n• Gated Recurrent Unit (GRU)\n• Bidirectional LSTM (BiLSTM)", ha='center', va='center', color='white', weight='bold', fontsize=8)
    
    # Connections
    ax.annotate('', xy=(0.32, 0.55), xytext=(0.23, 0.55), arrowprops=dict(arrowstyle="->", color="#38bdf8", lw=2))
    ax.annotate('', xy=(0.6, 0.72), xytext=(0.5, 0.72), arrowprops=dict(arrowstyle="->", color="#10b981", lw=2))
    ax.annotate('', xy=(0.6, 0.3), xytext=(0.5, 0.3), arrowprops=dict(arrowstyle="->", color="#f59e0b", lw=2))
    
    plt.title("Figure 3: AI Classifier Engines & Dynamic Input Shape Adaptation (adapt_dl_input)", fontsize=12, weight='bold', pad=15)
    plt.tight_layout()
    output_path = os.path.join("figures", "model_architecture_diagram.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Saved: {output_path}")

def create_xai_framework_diagram():
    """Figure 4: Dual-Perspective XAI Framework Schematic"""
    fig, ax = plt.subplots(figsize=(11, 6), dpi=300)
    ax.axis('off')
    
    # Black Box Input
    rect_bb = patches.FancyBboxPatch((0.05, 0.38), 0.22, 0.34, boxstyle="round,pad=0.02", fc="#0f172a", ec="#818cf8", lw=2)
    ax.add_patch(rect_bb)
    ax.text(0.16, 0.55, "Trained Black-Box Model\n(MLP / Random Forest / XGBoost)\n+ Test Packet Instance x", ha='center', va='center', color='white', weight='bold', fontsize=8.5)
    
    # SHAP Branch
    rect_shap = patches.FancyBboxPatch((0.37, 0.56), 0.28, 0.3, boxstyle="round,pad=0.02", fc="#1e293b", ec="#38bdf8", lw=1.5)
    ax.add_patch(rect_shap)
    ax.text(0.51, 0.71, "SHAP Cooperative Game Engine\n• Global Beeswarm Feature Effect\n• Mean Absolute Bar Ranking\n• Single-Packet Waterfall Attributions", ha='center', va='center', color='white', weight='bold', fontsize=8)
    
    # LIME Branch
    rect_lime = patches.FancyBboxPatch((0.37, 0.14), 0.28, 0.3, boxstyle="round,pad=0.02", fc="#1e293b", ec="#f59e0b", lw=1.5)
    ax.add_patch(rect_lime)
    ax.text(0.51, 0.29, "LIME Local Surrogate Engine\n• Neighborhood Perturbation Sampling\n• Local Linear Sparse Surrogate\n• Human-Readable IF-THEN Rules", ha='center', va='center', color='white', weight='bold', fontsize=8)
    
    # Output Action Box
    rect_out = patches.FancyBboxPatch((0.74, 0.35), 0.22, 0.4, boxstyle="round,pad=0.02", fc="#0284c7", ec="#38bdf8", lw=2)
    ax.add_patch(rect_out)
    ax.text(0.85, 0.55, "Actionable Security Output\n• Visual Layman Charts\n• SHA-256 Telemetry Proof\n• Automated iptables Drop Rules\n(e.g., udp.stream > 0.45)", ha='center', va='center', color='white', weight='bold', fontsize=8.5)
    
    # Arrows
    ax.annotate('', xy=(0.37, 0.71), xytext=(0.27, 0.6), arrowprops=dict(arrowstyle="->", color="#38bdf8", lw=2))
    ax.annotate('', xy=(0.37, 0.29), xytext=(0.27, 0.5), arrowprops=dict(arrowstyle="->", color="#f59e0b", lw=2))
    ax.annotate('', xy=(0.74, 0.6), xytext=(0.65, 0.71), arrowprops=dict(arrowstyle="->", color="#38bdf8", lw=2))
    ax.annotate('', xy=(0.74, 0.5), xytext=(0.65, 0.29), arrowprops=dict(arrowstyle="->", color="#f59e0b", lw=2))
    
    plt.title("Figure 4: Dual-Perspective XAI Interpretability Engine & Automated Mitigation Workflow", fontsize=12, weight='bold', pad=15)
    plt.tight_layout()
    output_path = os.path.join("figures", "xai_framework_block_diagram.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Saved: {output_path}")

if __name__ == "__main__":
    print("Generating 4 publication-quality architectural block diagrams...")
    create_preprocessing_flowchart()
    create_system_architecture_diagram()
    create_model_architecture_diagram()
    create_xai_framework_diagram()
    print("All 4 block diagrams generated successfully in 'figures/' directory.")
