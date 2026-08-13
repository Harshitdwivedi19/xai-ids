import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

from app.ui_components import apply_custom_styles, render_header
from app.predictor import IDSPredictor

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Streamlit Page Config
st.set_page_config(
    page_title="XAI-IDS: Explainable IoT Intrusion Detection System",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply CSS Theme
apply_custom_styles()

# Render Header
render_header()

# Initialize Predictor Engine
predictor = IDSPredictor()

# Multi-Tab Navigation
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 System Dashboard & Metrics",
    "🛡️ Live Intrusion Detector",
    "🧠 Explainable AI (SHAP & LIME)",
    "📄 Research Paper & Findings"
])

# ==============================================================================
# TAB 1: SYSTEM OVERVIEW & PERFORMANCE DASHBOARD
# ==============================================================================
with tab1:
    st.subheader("System Performance & Model Comparison Dashboard")
    st.markdown("Comparative evaluation of **4 Machine Learning** and **4 Deep Learning** models on the **Edge-IIoTset** dataset (156,986 preprocessed telemetry records across 15 attack types).")

    # KPI Metrics Row
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric(label="Top Deep Learning F1", value="0.9815", delta="MLP")
    with col2:
        st.metric(label="Top ML Model F1", value="0.9772", delta="Random Forest")
    with col3:
        st.metric(label="Fastest Inference", value="0.028s", delta="Decision Tree")
    with col4:
        st.metric(label="Attack Categories", value="15", delta="Edge-IIoTset")

    st.markdown("---")

    # Comparison Table
    st.write("### 📋 Unified Model Comparison Table")
    comp_csv = PROJECT_ROOT / "results" / "comparison.csv"
    if comp_csv.exists():
        comp_df = pd.read_csv(comp_csv)
        st.dataframe(
            comp_df.style.highlight_max(subset=["Accuracy", "Precision", "Recall", "F1 Score"], color="#1e3a8a"),
            use_container_width=True
        )
    else:
        st.info("Comparison table CSV not found.")

    st.markdown("---")

    # Charts
    c1, c2 = st.columns(2)
    with c1:
        st.write("#### F1 Score & Accuracy Comparison")
        fig1_path = PROJECT_ROOT / "figures" / "model_comparison.png"
        if fig1_path.exists():
            st.image(str(fig1_path), use_container_width=True)
    with c2:
        st.write("#### Training & Testing Time Latency")
        fig2_path = PROJECT_ROOT / "figures" / "execution_time_comparison.png"
        if fig2_path.exists():
            st.image(str(fig2_path), use_container_width=True)

# ==============================================================================
# TAB 2: LIVE INTRUSION DETECTOR (STEP-BY-STEP)
# ==============================================================================
with tab2:
    st.subheader("🛡️ Real-Time Network Packet Inspector & Intrusion Detector")
    st.markdown("Follow the easy 3-step pipeline below to inspect network packet telemetry and classify threat severity.")

    col_left, col_right = st.columns([1, 1.2])

    with col_left:
        st.markdown('<div class="step-card"><span class="step-number">STEP 1:</span> Select Trained Detection Model</div>', unsafe_allow_html=True)
        selected_model = st.selectbox(
            "Choose Classification Model:",
            ["Random Forest", "XGBoost", "Decision Tree", "MLP", "Logistic Regression"],
            index=0
        )

        st.markdown('<div class="step-card"><span class="step-number">STEP 2:</span> Choose Network Telemetry Source</div>', unsafe_allow_html=True)
        input_mode = st.radio("Telemetry Source:", ["Select Attack Preset", "Upload Packet CSV"], index=0)

        custom_vector = None
        sample_idx = 0

        if input_mode == "Select Attack Preset":
            presets = predictor.get_sample_presets()
            selected_attack = st.selectbox("Choose Sample Attack Preset:", list(presets.keys()), index=0)
            sample_idx = presets[selected_attack]
        else:
            st.info("💡 **Instructions for Uploading CSV**:\n- Upload any network flow CSV file.\n- Or download a sample CSV below to test.")
            
            # Sample CSV Download Button
            sample_csv_data = predictor.get_sample_csv_bytes()
            st.download_button(
                label="📥 Download Sample Packet CSV",
                data=sample_csv_data,
                file_name="sample_packet_telemetry.csv",
                mime="text/csv"
            )

            uploaded_file = st.file_uploader("Upload Network Telemetry CSV File:", type=["csv"])
            if uploaded_file is not None:
                try:
                    df_up = pd.read_csv(uploaded_file)
                    st.success(f"CSV uploaded! Total rows: {len(df_up)}")
                    st.dataframe(df_up.head(3), use_container_width=True)

                    # Row Selector
                    selected_row_num = st.number_input("Select Packet Row to Inspect:", min_value=1, max_value=len(df_up), value=1, step=1) - 1
                    X_scaled_up = predictor.preprocess_uploaded_df(df_up)
                    custom_vector = X_scaled_up[selected_row_num]
                except Exception as e_up:
                    st.error(f"Error parsing uploaded CSV: {e_up}")

        st.markdown('<div class="step-card"><span class="step-number">STEP 3:</span> Run Intrusion Detection</div>', unsafe_allow_html=True)
        run_btn = st.button("🚀 Analyze & Detect Intrusion", type="primary", use_container_width=True)

    with col_right:
        st.write("### 🔍 Classification Results & Threat Assessment")
        if run_btn:
            with st.spinner("Running telemetry feature extraction and model inference..."):
                if input_mode == "Upload Packet CSV" and custom_vector is not None:
                    res = predictor.predict_custom_vector(selected_model, custom_vector)
                else:
                    res = predictor.predict_sample(selected_model, sample_idx)

            if res is not None:
                pred_cls = res["predicted_class"]
                conf = res["confidence"]
                lat = res["latency_ms"]

                # Badge rendering
                if pred_cls == "Normal":
                    st.markdown('<div class="badge-normal">✅ TRAFFIC STATUS: NORMAL</div>', unsafe_allow_html=True)
                    st.success(f"No threat detected. Confidence: **{conf:.2%}**")
                else:
                    st.markdown(f'<div class="badge-attack">🚨 THREAT DETECTED: {pred_cls.upper()}</div>', unsafe_allow_html=True)
                    st.error(f"High risk cyber-attack detected! Confidence: **{conf:.2%}** | Threat Level: **HIGH / CRITICAL**")

                st.write(f"⏱️ **Inference Latency**: `{lat:.2f} ms`")

                # Confidence Progress
                st.write("#### Prediction Confidence Distribution")
                probs = res["probabilities"]
                classes = res["class_names"]
                top5_idx = np.argsort(probs)[-5:][::-1]

                for idx in top5_idx:
                    cname = classes[idx]
                    pval = probs[idx]
                    st.write(f"**{cname}**: `{pval:.2%}`")
                    st.progress(float(pval))

# ==============================================================================
# TAB 3: EXPLAINABLE AI (SHAP & LIME)
# ==============================================================================
with tab3:
    st.subheader("🧠 Dual-Perspective Explainable AI (SHAP & LIME)")
    st.markdown("Understand *why* a specific network packet was classified as malicious or benign using global and local feature explanations.")

    subtab_shap, subtab_lime = st.tabs(["📊 SHAP Multi-Perspective Suite", "🔍 LIME Local Rule Extraction"])

    with subtab_shap:
        st.write("### SHAP (SHapley Additive exPlanations) Visualizations")
        model_choice = st.selectbox("Select Model for SHAP Inspection:", ["Random Forest", "XGBoost", "Decision Tree", "MLP"])

        safe_m = model_choice.lower().replace(" ", "_")

        c1, c2, c3 = st.columns(3)
        with c1:
            st.write("#### 1. Beeswarm Summary Plot")
            f_beeswarm = PROJECT_ROOT / "figures" / f"shap_{safe_m}_beeswarm.png"
            if f_beeswarm.exists():
                st.image(str(f_beeswarm), use_container_width=True)
            else:
                st.info("Beeswarm plot loading...")
        with c2:
            st.write("#### 2. Feature Importance Bar Plot")
            f_bar = PROJECT_ROOT / "figures" / f"shap_{safe_m}_bar.png"
            if f_bar.exists():
                st.image(str(f_bar), use_container_width=True)
            else:
                st.info("Bar plot loading...")
        with c3:
            st.write("#### 3. Local Waterfall Explanation")
            f_wf = PROJECT_ROOT / "figures" / f"shap_{safe_m}_waterfall.png"
            if f_wf.exists():
                st.image(str(f_wf), use_container_width=True)
            else:
                st.info("Waterfall plot loading...")

    with subtab_lime:
        st.write("### LIME Local Instance Rule Extraction & Firewall Synthesis")
        st.markdown("LIME extracts explicit rule conditions (e.g. `udp.stream > 0.45`) for Security Operations Center (SOC) analysts.")

        l1, l2, l3 = st.columns(3)
        with l1:
            st.write("#### DDoS UDP Packet LIME Rules")
            lime_rf = PROJECT_ROOT / "results" / "lime_plots" / "lime_random_forest_ddos_udp.png"
            if lime_rf.exists():
                st.image(str(lime_rf), use_container_width=True)
                st.code("Recommended Action:\niptables -A INPUT -p udp -m string --algo bm --string 'udp.stream > 0.45' -j DROP", language="bash")
        with l2:
            st.write("#### SQL Injection Packet LIME Rules")
            lime_xgb = PROJECT_ROOT / "results" / "lime_plots" / "lime_xgboost_sql_injection.png"
            if lime_xgb.exists():
                st.image(str(lime_xgb), use_container_width=True)
                st.code("Recommended Action:\niptables -A INPUT -p tcp --dport 80 -m string --string 'SELECT' -j DROP", language="bash")
        with l3:
            st.write("#### Ransomware Telemetry LIME Rules")
            lime_mlp = PROJECT_ROOT / "results" / "lime_plots" / "lime_mlp_ransomware.png"
            if lime_mlp.exists():
                st.image(str(lime_mlp), use_container_width=True)
                st.code("Recommended Action:\niptables -A INPUT -p tcp --dport 8080 -j DROP", language="bash")

# ==============================================================================
# TAB 4: RESEARCH PAPER & FINDINGS
# ==============================================================================
with tab4:
    st.subheader("📄 Research Paper & Project Findings")

    p1, p2 = st.tabs(["📝 Text Findings Report", "📜 IEEE Paper Document"])

    with p1:
        findings_file = PROJECT_ROOT / "findings_summary.txt"
        if findings_file.exists():
            st.text_area("Full Findings Report", findings_file.read_text(encoding="utf-8"), height=500)
        else:
            st.info("Findings text report not found.")

    with p2:
        paper_file = PROJECT_ROOT / "paper" / "paper.md"
        if paper_file.exists():
            st.markdown(paper_file.read_text(encoding="utf-8"))
        else:
            st.info("Paper markdown document not found.")
