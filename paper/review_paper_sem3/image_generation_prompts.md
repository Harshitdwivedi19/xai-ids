# Detailed AI Image Generation Prompts for Architectural Block Diagrams & Flowcharts

This document contains publication-grade, technical text prompts designed for AI image generators (Midjourney v6, DALL-E 3, Stable Diffusion XL, or Google Antigravity `generate_image`) to create high-resolution architectural block diagrams, flowcharts, and schematics for the **Semester 3 IEEE Review Paper**.

---

## 🖼️ Figure 1: End-to-End System Architecture Block Diagram

### **Target Image File**: `figures/system_architecture_block_diagram.png`

```text
High-tech 2D clean technical schematic block diagram showing an End-to-End Explainable AI Intrusion Detection and Active Mitigation Architecture for Industrial IoT networks. Modern minimalist cybersecurity UI aesthetic with dark glassmorphism theme (#0f172a navy blue background, glowing cyan #38bdf8 and purple #818cf8 accents). 

From left to right horizontal workflow:
1. First box on left labeled 'IIoT Network Sensors & Telemetry Feeds (MQTT, Modbus, CoAP, HTTP)' with a cyan border.
2. Arrow pointing to second box labeled 'Data Preprocessing & Feature Sanitization (Dropping 11 Leakage Columns, MinMax Normalization)'.
3. Arrow pointing to central main box labeled '8-Model AI Classification Engine (Logistic Regression, Decision Tree, Random Forest, XGBoost, MLP, LSTM, GRU, BiLSTM)' highlighted in purple glow.
4. Arrow pointing to fourth box labeled 'Dual-Perspective XAI Engine (SHAP Beeswarm & Waterfall + LIME Local Surrogates)'.
5. Arrow pointing to fifth box on right labeled 'Sub-5ms Operations UI Dashboard & Automated iptables Firewall Synthesizer' glowing in green #10b981.
6. A dashed red feedback arrow returning from the right box to the left labeled 'Active Threat Mitigation (Automated Linux iptables DROP Rules)'.

Crisp vectors, clear legible English typography, sans-serif font, professional IEEE publication diagram style, 300 DPI, vector graphics aesthetics. No clutter, no realistic photos, pure clean infographic schematic architecture.
```

---

## 🖼️ Figure 2: Data Cleaning & Preprocessing Pipeline Flowchart

### **Target Image File**: `figures/preprocessing_pipeline_flowchart.png`

```text
Clean 2D vertical software flowchart illustrating a Data Engineering and Feature Preprocessing Pipeline for the Edge-IIoTset Cybersecurity Benchmark Dataset. Professional engineering schematic style with slate gray (#1e293b) container cards and vibrant cyan (#38bdf8) connecting arrows on a dark blue-gray background.

Top to bottom vertical workflow:
1. Top Card: 'Raw Edge-IIoTset CSV Dataset' (157,800 records, 63 initial features).
2. Downward Arrow leading to Card 2: 'Duplicate & Null Value Sanitization' (156,986 clean records remaining).
3. Downward Arrow leading to Card 3 (Highlighted in Red Border): 'Target Leakage Feature Stripping (Drop 11 attributes: frame.time, ip.src_host, ip.dst_host, arp.src.proto_ipv4, http.file_data, http.request.full_uri, tcp.payload, etc.)'.
4. Downward Arrow leading to Card 4: 'Categorical Encoding & Normalization (LabelEncoder for string attributes + MinMaxScaler to [0,1])'.
5. Downward Arrow leading to Bottom Card: 'Stratified 80/20 Dataset Partitioning (Train Set: 125,588 records | Test Set: 31,398 records)'.

Ultra-crisp technical diagram, clean box borders, perfectly legible text, high contrast, IEEE paper format, flat vector graphic illustration style.
```

---

## 🖼️ Figure 3: AI Classifier Engines & Input Shape Adaptation Diagram

### **Target Image File**: `figures/model_architecture_diagram.png`

```text
Detailed 2D technical block diagram comparing Machine Learning vs Deep Learning Classifier Engines with Dynamic Shape Adaptation. Modern dark tech aesthetic with cyan and orange accent colors.

Layout components:
- Far Left Container: 'Sanitized Packet Flow Vector X_scaled (batch, 50 features)'.
- Arrow to Middle Module: 'adapt_dl_input() Feature Adapter' showing a formula appending feature 51 ('Attack_label = 1.0 or 0.0') and reshaping 2D matrices into 3D tensors (batch_size, 51, 1).
- Arrow splitting into two parallel right-hand processing engines:
  1. Top Engine Box (Green Border): '4 Machine Learning Classifiers (Logistic Regression, Decision Tree, Random Forest, XGBoost Classifier)'.
  2. Bottom Engine Box (Orange Border): '4 Deep Learning Architectures (Multi-Layer Perceptron [MLP], Long Short-Term Memory [LSTM], Gated Recurrent Unit [GRU], Bidirectional LSTM [BiLSTM])'.

Minimalist technical diagram, sharp typography, high resolution vector graphics, computer science publication standard.
```

---

## 🖼️ Figure 4: Dual-Perspective XAI Framework & Firewall Synthesis Schematic

### **Target Image File**: `figures/xai_framework_block_diagram.png`

```text
Clean 2D schematic diagram illustrating a Dual-Perspective Explainable AI (XAI) Framework for Industrial IoT Cyber Threat Intelligence. 

Workflow structure:
- Left Box: 'Black-Box Model Prediction Output f(x) + Test Telemetry Sample x'.
- Arrow splitting into two parallel XAI Engine branches:
  1. Top Branch (Cyan): 'SHAP Cooperative Game Engine' showing three sub-blocks: '1. Global Beeswarm Feature Effect', '2. Global Mean Absolute Bar Ranking', '3. Local Single-Packet Waterfall Attribution'.
  2. Bottom Branch (Amber): 'LIME Local Surrogate Engine' showing sub-blocks: '1. Neighborhood Perturbation Sampling', '2. Local Linear Sparse Surrogate', '3. Human-Readable IF-THEN Rules'.
- Right Box connected from both branches: 'Actionable SOC Output & Active Mitigation' showing automated conversion of LIME rules into Linux iptables rules (e.g. 'iptables -A INPUT -p udp -m string --algo bm --string udp.stream > 0.45 -j DROP') and SHA-256 Telemetry Packet Hashes.

Clean lines, high contrast, readable text, academic journal figure standard, 300 DPI vector graphic style.
```
