# 📐 Architecture Flowcharts & AI Generation Prompts

This document provides exact **Mermaid flowchart schemas, structural architectural diagrams, and high-resolution AI image generation prompts** for:
1. **The Base Paper Model Architecture** (*Sharma et al., IEEE JIOT 2023 Benchmark*)
2. **Our Proposed Extended System Model Architecture** (*8-Model Hybrid ML/DL + Dual XAI*)
3. **Comparative Architecture Flowchart** (*Base Paper vs. Our Proposed System*)
4. **Systematic Review Paper Methodology & PRISMA Flowchart**
5. **Review Paper XAI Theoretical Taxonomy Architecture**

---

## 📌 Table of Contents
- [1. Base Paper Model Architecture (Sharma et al.)](#1-base-paper-model-architecture-sharma-et-al)
- [2. Our Proposed Extended Model Architecture](#2-our-proposed-extended-model-architecture)
- [3. Comparative Flowchart: Base Model vs. Proposed Extended Model](#3-comparative-flowchart-base-model-vs-proposed-extended-model)
- [4. Review Paper Systematic Methodology & PRISMA Flowchart](#4-review-paper-systematic-methodology--prisma-flowchart)
- [5. Review Paper XAI Theoretical Taxonomy Architecture](#5-review-paper-xai-theoretical-taxonomy-architecture)

---

## 1. Base Paper Model Architecture (Sharma et al.)

**Paper Citation**: *Sharma, B., Pokhrel, S. R., & Joshi, G. P. (2023). Explainable AI for Next-Generation Industrial IoT Cybersecurity. IEEE Internet of Things Journal.*  
**Overview**: Traditional baseline architecture utilizing basic IoT datasets, 4 traditional ML classifiers, and basic 1D global SHAP feature bar charts.

### 🧜‍♂️ Mermaid Diagram Code
```mermaid
flowchart TD
    subgraph Base_Data ["1. Dataset and Preprocessing"]
        A1["UNSW-NB15 / Basic Legacy IoT Datasets"]
        A2["Basic Label Encoding and MinMax Scaling"]
        A1 --> A2
    end

    subgraph Base_Models ["2. Baseline Classifiers (4 Models)"]
        B1["Random Forest"]
        B2["Decision Tree"]
        B3["Support Vector Machine (SVM)"]
        B4["Naive Bayes"]
        A2 --> B1
        A2 --> B2
        A2 --> B3
        A2 --> B4
    end

    subgraph Base_XAI ["3. Basic XAI Layer"]
        C1["1D Global SHAP Feature Bar Chart"]
        B1 --> C1
        B2 --> C1
        B3 --> C1
        B4 --> C1
    end

    subgraph Base_Out ["4. Evaluation Results"]
        D1["Multi-Class F1-Score: ~0.9250"]
        C1 --> D1
    end
```

### 🖼️ AI Image Generator Prompt (DALL-E 3 / Midjourney / Flux)
> **Prompt**:  
> `Engineering architectural diagram of a baseline machine learning security model for IoT intrusion detection. Modern 2D flat vector style on a crisp white background. 4 sequential blocks labeled: 1. Legacy Dataset (UNSW-NB15), 2. Baseline Classifiers (Random Forest, Decision Tree, SVM, Naive Bayes), 3. Basic 1D SHAP Feature Importance Bar Chart, 4. Multi-Class Evaluation Output (F1-Score: 0.9250). Clean navy blue and gray color palette, sharp arrows, minimalist academic paper style --ar 16:9`

---

## 2. Our Proposed Extended Model Architecture

**Overview**: Extended 8-model hybrid architecture (4 ML + 4 DL) operating on 156,986 Edge-IIoTset packet vectors, paired with a dual-perspective XAI engine (SHAP Beeswarm/Bar/Waterfall + LIME local linear surrogates).

### 🧜‍♂️ Mermaid Diagram Code
```mermaid
flowchart TD
    subgraph P1 ["1. Edge-IIoTset Dataset and Feature Engineering"]
        In["Edge-IIoTset: 156,986 Instances | 15 Threat Classes"]
        Clean["Drop Identifier Leakage: frame.time, ip.src, ip.dst"]
        Encode["LabelEncoder + StandardScaler Normalization"]
        In --> Clean
        Clean --> Encode
    end

    subgraph P2 ["2. Parallel Multi-Model Classifier Zoo (8 Architectures)"]
        subgraph ML_Branch ["Machine Learning Ensembles"]
            RF["Random Forest"]
            XGB["XGBoost"]
            DT["Decision Tree"]
            LR["Logistic Regression"]
        end
        subgraph DL_Branch ["Deep Sequential Neural Networks"]
            MLP["Multi-Layer Perceptron"]
            LSTM["LSTM Recurrent Net"]
            GRU["GRU Gated Net"]
            BiLSTM["Bidirectional LSTM"]
        end
        Encode -->|2D Matrices| ML_Branch
        Encode -->|3D Reshaped Tensors| DL_Branch
    end

    subgraph P3 ["3. Dual-Perspective XAI Explainability Engine"]
        SHAP_Engine["Global SHAP Engine: Beeswarm + Summary Bar + Waterfall"]
        LIME_Engine["Local LIME Engine: Feature Perturbation Surrogate Rules"]
        ML_Branch --> SHAP_Engine
        ML_Branch --> LIME_Engine
        DL_Branch --> SHAP_Engine
        DL_Branch --> LIME_Engine
    end

    subgraph P4 ["4. Advanced Evaluation and Results"]
        Metrics["F1-Score: 0.9815 MLP / 0.9772 RF | Latency < 5ms"]
        SHAP_Engine --> Metrics
        LIME_Engine --> Metrics
    end
```

### 🖼️ AI Image Generator Prompt
> **Prompt**:  
> `High-level technical architecture diagram of an advanced Explainable AI Intrusion Detection System (XAI-IDS). Modern dark slate background with glowing neon cyan, magenta, and amber vector components. Phase 1 (Top): Edge-IIoTset dataset node with feature leakage dropping and StandardScaler. Phase 2 (Center): Parallel 8-model AI engine splitting into 4 Machine Learning algorithms (RF, XGBoost, DT, LR) and 4 Deep Neural Networks (BiLSTM, GRU, LSTM, MLP). Phase 3 (Bottom): Dual XAI engine generating SHAP beeswarm scatter plots and LIME feature perturbation rules. Phase 4: Output metrics card showing F1-Score of 0.9815 and sub-5ms latency. Ultra-clean typography, IEEE publication ready --ar 16:9`

---

## 3. Comparative Flowchart: Base Model vs. Proposed Extended Model

**Overview**: Side-by-side structural comparison showing methodological extensions and performance gains of our proposed system over the baseline model.

### 3.1 Comparison Table Summary

| Component | Base Paper Model (Sharma et al.) | Our Proposed Extended Model |
| :--- | :--- | :--- |
| **Dataset Benchmark** | UNSW-NB15 / Legacy Datasets | **Modern Edge-IIoTset** (156,986 samples, 15 attack classes) |
| **Classifier Scope** | 4 ML Models (RF, DT, SVM, NB) | **8 Models** (4 ML: RF, XGB, DT, LR + 4 DL: MLP, LSTM, GRU, BiLSTM) |
| **Data Tensor Input** | 2D Matrices Only | **2D Matrices + 3D Reshaped Sequential Tensors** |
| **Highest F1-Score** | ~0.9250 | **0.9815** (MLP) & **0.9772** (Random Forest) |
| **XAI Methodology** | Basic 1D SHAP Bar Charts | **Dual XAI** (SHAP Beeswarm + Summary + Waterfall + LIME Rules) |

### 🧜‍♂️ Mermaid Diagram Code
```mermaid
flowchart LR
    subgraph BASE ["Base Paper Architecture (Sharma et al.)"]
        direction TB
        B_Data["UNSW-NB15 Dataset"] --> B_Models["4 ML Models: RF, DT, SVM, NB"]
        B_Models --> B_XAI["Basic 1D SHAP Bar Chart"]
        B_XAI --> B_Res["F1-Score: ~0.9250"]
    end

    subgraph PROPOSED ["Our Proposed Extended Architecture"]
        direction TB
        P_Data["Edge-IIoTset 15-Class Dataset"] --> P_Models["8 Models: 4 ML + 4 DL"]
        P_Models --> P_XAI["Dual XAI: SHAP Beeswarm/Waterfall + LIME Rules"]
        P_XAI --> P_Res["F1-Score: 0.9815 | Latency < 5ms"]
    end

    BASE -->|"Extended and Improved"| PROPOSED
```

### 🖼️ AI Image Generator Prompt
> **Prompt**:  
> `Comparative side-by-side architectural flowchart diagram comparing a Baseline AI Security Model (Left Container) against an Extended Proposed XAI-IDS Model (Right Container). Left container styled in muted gray showing 4 basic ML models and a simple 1D bar chart with F1-score 0.9250. Right container styled in vibrant glowing cyan and emerald green showing 8 hybrid ML/DL models (BiLSTM, XGBoost, Random Forest), dual-perspective SHAP and LIME explainability, and F1-score 0.9815. Connecting arrow labeled 'Key Extensions: +6.1% F1-Score & Deep Learning Support'. Clean white background, publication graphics --ar 16:9`

---

## 4. Review Paper Systematic Methodology & PRISMA Flowchart

**Overview**: Standard 4-phase PRISMA literature review flowchart mapping systematic paper identification, deduplication, screening, eligibility, and inclusion for survey papers.

### mermaid Diagram Code
```mermaid
flowchart TD
    subgraph Phase1 ["1. Identification"]
        A1["Databases Searched: IEEE Xplore, ACM DL, ScienceDirect, Springer"]
        A2["Search Query: ('XAI' OR 'Explainable AI') AND ('IoT Intrusion Detection')"]
        A1 --> A2
    end

    subgraph Phase2 ["2. Screening"]
        B1["Total Initial Studies Identified: N = 925"]
        B2["Duplicates Removed: - 215"]
        B3["Title and Abstract Screening: N = 710"]
        B4["Irrelevant Studies Excluded: - 480"]
        A2 --> B1
        B1 --> B2
        B2 --> B3
        B3 --> B4
    end

    subgraph Phase3 ["3. Eligibility"]
        C1["Full-Text Articles Assessed: N = 230"]
        C2["Excluded: Lacking Quantitative XAI Evaluation (-95)"]
        C3["Excluded: Non-IoT Network Scenarios (-45)"]
        B4 --> C1
        C1 --> C2
        C2 --> C3
    end

    subgraph Phase4 ["4. Final Included Studies"]
        D1["Final Quantitative Review Pool: N = 90 Core Papers"]
        C3 --> D1
    end
```

### 🖼️ AI Image Generator Prompt
> **Prompt**:  
> `PRISMA systematic literature review methodology flowchart for a computer science survey paper. Crisp 2D vector graphic on a clean white background. 4 horizontal stages: Identification (Blue), Screening (Teal), Eligibility (Amber), and Inclusion (Green). Top stage shows database logos for IEEE Xplore, ACM, ScienceDirect, and Springer. Funnel arrows clearly track study filtration from 925 initial papers down to 90 final included survey papers. High contrast, sharp text, IEEE survey paper standard --ar 16:9`

---

## 5. Review Paper XAI Theoretical Taxonomy Architecture

**Overview**: Comprehensive theoretical taxonomy tree classifying Explainable AI frameworks across Scope, Dependency, Timeframe, and Output Type.

### mermaid Diagram Code
```mermaid
flowchart TD
    Taxonomy["XAI Taxonomy in IoT Cybersecurity"] --> Scope{"Explanation Scope"}
    Taxonomy --> Dep{"Model Dependency"}
    Taxonomy --> Time{"Explanation Timeframe"}
    Taxonomy --> Format{"Output Format"}

    Scope --> Global["Global Interpretability: Entire Model Behavior"]
    Scope --> Local["Local Interpretability: Specific Instance Decision"]

    Dep --> Agnostic["Model-Agnostic: SHAP, LIME, Anchor, Surrogates"]
    Dep --> Specific["Model-Specific: TreeSHAP, Integrated Gradients, Grad-CAM"]

    Time --> PostHoc["Post-Hoc Explanations: Applied to Black-Box Models"]
    Time --> Intrinsic["Intrinsic / Ante-Hoc: Decision Trees, Rule Sets"]

    Format --> FeatureAttr["Feature Attribution: Shapley Values and Perturbations"]
    Format --> RuleBased["Decision Rules: IF-THEN Conditions"]

    Global --> SHAP_G["SHAP Summary and Beeswarm"]
    Local --> LIME_L["LIME Local Rules"]
```

### 🖼️ AI Image Generator Prompt
> **Prompt**:  
> `Taxonomy tree diagram classifying Explainable Artificial Intelligence (XAI) methodologies in IoT cybersecurity. A central root node 'XAI Taxonomy' branches into 4 main dimensions: Explanation Scope (Global vs Local), Model Dependency (Model-Agnostic vs Model-Specific), Timeframe (Post-Hoc vs Intrinsic), and Output Format (Feature Attribution vs Rules). Sub-nodes detail SHAP, LIME, Decision Trees, and Integrated Gradients. Minimalist vector art, white background, navy and teal accent cards, IEEE review paper format --ar 16:9`
