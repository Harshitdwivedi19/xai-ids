import streamlit as st

def apply_custom_styles():
    """
    Apply custom CSS for dark mode glassmorphism UI.
    """
    st.markdown("""
        <style>
        /* Main background & fonts */
        .stApp {
            background-color: #0f172a;
            color: #f8fafc;
            font-family: 'Inter', sans-serif;
        }

        /* Top Header Container */
        .header-container {
            background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
            border: 1px solid #334155;
            padding: 24px;
            border-radius: 16px;
            margin-bottom: 25px;
            box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.3);
        }

        .header-title {
            font-size: 2.2rem;
            font-weight: 800;
            background: linear-gradient(90deg, #38bdf8, #818cf8);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 8px;
        }

        .header-subtitle {
            color: #94a3b8;
            font-size: 1.05rem;
        }

        /* Metric Cards */
        .metric-card {
            background: rgba(30, 41, 59, 0.7);
            backdrop-filter: blur(10px);
            border: 1px solid #334155;
            padding: 20px;
            border-radius: 12px;
            text-align: center;
            transition: transform 0.2s ease, border-color 0.2s ease;
        }

        .metric-card:hover {
            transform: translateY(-2px);
            border-color: #38bdf8;
        }

        .metric-value {
            font-size: 1.8rem;
            font-weight: 700;
            color: #38bdf8;
        }

        .metric-label {
            font-size: 0.85rem;
            color: #94a3b8;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }

        /* Attack Status Badges */
        .badge-normal {
            background-color: rgba(16, 185, 129, 0.2);
            color: #10b981;
            border: 1px solid #10b981;
            padding: 8px 16px;
            border-radius: 20px;
            font-weight: 700;
            font-size: 1.1rem;
            display: inline-block;
        }

        .badge-attack {
            background-color: rgba(239, 68, 68, 0.2);
            color: #ef4444;
            border: 1px solid #ef4444;
            padding: 8px 16px;
            border-radius: 20px;
            font-weight: 700;
            font-size: 1.1rem;
            display: inline-block;
        }

        /* Step Guidance Cards */
        .step-card {
            background: #1e293b;
            border-left: 4px solid #38bdf8;
            padding: 14px 18px;
            border-radius: 8px;
            margin-bottom: 15px;
        }

        .step-number {
            font-weight: 800;
            color: #38bdf8;
            font-size: 1.1rem;
        }
        </style>
    """, unsafe_allow_html=True)

def render_header():
    """
    Render top application title header.
    """
    st.markdown("""
        <div class="header-container">
            <div class="header-title">🛡️ XAI-IDS: Explainable IoT Intrusion Detection System</div>
            <div class="header-subtitle">
                Real-Time Cyber Threat Classification & Dual-Perspective XAI (SHAP & LIME) for Edge-IIoT Networks
            </div>
        </div>
    """, unsafe_allow_html=True)

def render_metric_card(label, value, delta=None):
    """
    Render custom metric card.
    """
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{value}</div>
            <div class="metric-label">{label}</div>
        </div>
    """, unsafe_allow_html=True)
