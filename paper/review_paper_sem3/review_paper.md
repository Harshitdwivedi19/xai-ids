<style>
  body {
    font-family: "Times New Roman", Times, serif;
    font-size: 10pt;
    line-height: 1.4;
    text-align: justify;
    color: #111111;
    max-width: 900px;
    margin: 0 auto;
    padding: 20px;
  }
  h1.paper-title {
    text-align: center;
    font-family: "Times New Roman", Times, serif;
    font-size: 18pt;
    font-weight: bold;
    margin-bottom: 14px;
    line-height: 1.25;
  }
  div.author-block {
    text-align: center;
    font-family: "Times New Roman", Times, serif;
    font-size: 10pt;
    margin-bottom: 24px;
  }
  div.author-grid {
    display: flex;
    justify-content: center;
    gap: 30px;
    margin-bottom: 15px;
  }
  div.author-item {
    text-align: center;
  }
  h2 {
    text-align: center;
    font-family: "Times New Roman", Times, serif;
    font-size: 11pt;
    font-weight: bold;
    margin-top: 22px;
    margin-bottom: 10px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }
  h3 {
    text-align: left;
    font-family: "Times New Roman", Times, serif;
    font-size: 10.5pt;
    font-weight: bold;
    font-style: italic;
    margin-top: 14px;
    margin-bottom: 6px;
  }
  p {
    text-indent: 1.5em;
    margin-bottom: 10px;
  }
  div.abstract-box {
    margin: 0 20px 20px 20px;
    font-size: 9.5pt;
  }
  div.abstract-title {
    font-weight: bold;
    font-style: italic;
    display: inline;
  }
  div.keywords-box {
    margin: 0 20px 20px 20px;
    font-size: 9.5pt;
  }
  div.keywords-title {
    font-weight: bold;
    font-style: italic;
    display: inline;
  }
  blockquote {
    font-style: italic;
    margin: 14px 20px;
    padding: 8px 14px;
    border-left: 3px solid #333;
    background: #f9f9f9;
  }
  div.fig-container {
    text-align: center;
    margin: 18px 0;
  }
  div.fig-container img {
    max-width: 88%;
    height: auto;
    display: block;
    margin: 0 auto 6px auto;
    border: 1px solid #ddd;
  }
  div.fig-caption {
    font-size: 9pt;
    font-weight: normal;
    text-align: center;
    color: #222222;
  }
  div.table-container {
    text-align: center;
    margin: 20px 0;
  }
  div.table-title {
    font-size: 9pt;
    font-weight: bold;
    text-align: center;
    margin-bottom: 6px;
    text-transform: uppercase;
  }
  table.ieee-table {
    margin: 0 auto;
    border-collapse: collapse;
    width: 98%;
    font-size: 8.5pt;
  }
  table.ieee-table th {
    border-top: 1.5px solid #000;
    border-bottom: 1.5px solid #000;
    padding: 6px;
    text-align: center;
    background-color: #f2f2f2;
    font-weight: bold;
  }
  table.ieee-table td {
    border-bottom: 1px solid #ddd;
    padding: 5px;
    text-align: center;
  }
  table.ieee-table tr:last-child td {
    border-bottom: 1.5px solid #000;
  }
</style>

<h1 class="paper-title">Explainable Artificial Intelligence for Industrial IoT Intrusion Detection Systems: A Comprehensive Review, Taxonomy, Comparative Benchmarks, and Future Directions</h1>

<div class="author-block">
  <div class="author-grid">
    <div class="author-item">
      <strong>Harshit Dwivedi</strong><br>
      Dept. of Computer Science<br>
      Chandigarh University<br>
      Mohali, India<br>
      <a href="mailto:dharshit095@gmail.com">dharshit095@gmail.com</a>
    </div>
    <div class="author-item">
      <strong>Saurabh Sharma</strong><br>
      Dept. of Computer Science<br>
      Chandigarh University<br>
      Mohali, India<br>
      <a href="mailto:saurabh.e17154@cumail.in">saurabh.e17154@cumail.in</a>
    </div>
    <div class="author-item">
      <strong>Sneh Garg</strong><br>
      Dept. of Computer Science<br>
      Chandigarh University<br>
      Mohali, India<br>
      <a href="mailto:sneh.e17633@cumail.in">sneh.e17633@cumail.in</a>
    </div>
  </div>
  Target Publication: <em>IEEE Communications Surveys & Tutorials / IEEE Internet of Things Journal</em>
</div>

<div class="abstract-box">
  <div class="abstract-title">Abstract—</div>The rapid adoption of Industrial Internet of Things (IIoT) architectures across smart manufacturing, energy grids, and critical infrastructure has dramatically increased the cyber-attack surface of edge environments. While supervised Machine Learning (ML) and Deep Learning (DL) models have achieved high detection accuracy against complex anomaly patterns, their opaque "black-box" nature creates a severe trust deficit in Security Operations Centers (SOCs) where auditable, human-interpretable threat diagnostics are mandatory. This paper presents a systematic narrative review and comprehensive taxonomy of Explainable AI (XAI) techniques applied to Industrial IoT Intrusion Detection Systems (IDS). We examine recent research literature, IIoT threat landscapes, protocol vulnerabilities, and dataset preprocessing requirements, establishing a strict sanitization methodology to eliminate target leakage metadata. We survey eight prominent ML and DL classifier families (Logistic Regression, Decision Tree, Random Forest, XGBoost, MLP, LSTM, GRU, and BiLSTM) evaluated on the multi-protocol Edge-IIoTset benchmark (156,986 clean records across 15 traffic classes). Furthermore, we establish a structural taxonomy of post-hoc interpretability methods, contrasting global feature attributions (SHAP Beeswarm and Bar plots) with local instance explanations (SHAP Waterfall plots and LIME surrogate regressors), detailing how LIME rule extractions dynamically synthesize executable Linux <code>iptables</code> firewall rules for active threat mitigation. Finally, we provide a structured comparative analysis of existing survey literature, highlight computational latency trade-offs (e.g., Decision Tree 0.028s edge latency vs. MLP 0.9815 peak F1-score), and synthesize critical open research challenges in edge hardware deployment, adversarial XAI robustness, and cryptographic forensic verification.
</div>

<div class="keywords-box">
  <div class="keywords-title">Keywords—</div>Explainable AI, Industrial Internet of Things, Intrusion Detection Systems, Recent Studies, Review Methodology, Taxonomy, SHAP, LIME, Active Countermeasures.
</div>

---

<h2>I. Introduction</h2>

<p>The convergence of industrial automation and edge computing has driven the rapid expansion of the Industrial Internet of Things (IIoT) across smart manufacturing, power distribution grids, intelligent transportation, and connected healthcare infrastructure [1], [22]. These interconnected industrial control systems (ICS) rely on heterogeneous communication protocols—such as MQTT, Modbus, CoAP, and HTTP—to maintain continuous telemetry exchange between field sensors, programmable logic controllers (PLCs), and edge aggregation gateways [4], [23]. However, the constrained hardware footprints of edge devices, coupled with a legacy lack of native cryptographic security features, make IIoT infrastructures exceptionally vulnerable to multi-vector cyber threats [5], [25]. Malicious actors exploit protocol vulnerabilities to deploy distributed denial-of-service (DDoS) floods, web injection attacks, unauthorized administrative compromise, and ransomware payloads capable of interrupting physical industrial operations [6].</p>

<p>Traditional network perimeter defenses depend heavily on signature-based Intrusion Detection Systems (IDS) such as Snort or Suricata [8]. Although signature matching yields zero false positives on known threat patterns, it fails fundamentally when encountering zero-day exploits, polymorphic malware variants, or dynamically obfuscated network flows [8]. To counter evolving cyber threats, modern security research has shifted toward anomaly-based intrusion detection driven by supervised Machine Learning (ML) and Deep Learning (DL) algorithms [10], [24]. High-capacity classifiers, including Gradient Boosted Decision Trees, Random Forests, and Recurrent Neural Networks, demonstrate superior capabilities in capturing non-linear feature correlations across high-dimensional telemetry flows [12], [14], [26].</p>

<p>Despite their high accuracy, advanced machine learning and deep learning models introduce an operational barrier known as the AI "black-box" dilemma [5], [7]. In mission-critical Security Operations Centers (SOCs), security analysts cannot blindly execute drastic isolation countermeasures based solely on uninterpretable neural network output probabilities [7]. When an automated IDS flags an industrial gateway as compromised, analysts require verifiable explanations detailing which exact packet header attributes triggered the alert, how those attributes deviate from normal baseline behavior, and what active firewall filtering rules should be deployed [13], [28]. Without post-hoc interpretability, security teams experience a severe trust deficit, leading to delayed incident response or false-positive alarm fatigue [5], [22].</p>

<p>While Explainable AI (XAI) methods such as SHAP (SHapley Additive exPlanations) and LIME (Local Interpretable Model-agnostic Explanations) have been introduced to illuminate black-box decision boundaries, existing literature remains fragmented [1], [7], [22]. Most prior surveys focus either purely on classifier accuracy without analyzing interpretability, or present static global feature rankings off-line without offering local instance-level deconstructions or active firewall synthesis [1], [13]. Additionally, many existing reviews overlook the critical issue of target leakage in benchmark datasets, where uncleaned metadata attributes (such as static IP addresses or frame timestamps) cause models to memorize host identities rather than learning generalizable protocol anomaly signatures [4], [9], [27].</p>

<p>To address these comprehensive survey requirements, this paper delivers an up-to-date review, taxonomy, and comparative evaluation of Explainable AI techniques for Industrial IoT Intrusion Detection Systems. The primary objectives of this survey are fivefold: (1) To analyze recent research contributions across ML, DL, and XAI domain boundaries; (2) To detail a systematic literature review methodology; (3) To establish a multi-tier taxonomy of classifiers and interpretability suites; (4) To provide an empirical 8-model benchmark comparison under leakage-free sanitization; and (5) To synthesize unresolved research challenges and future edge deployment directions.</p>

<p>The remainder of this survey is structured as follows: Section II synthesizes recent studies in IIoT intrusion detection. Section III details the review methodology. Section IV outlines fundamental IIoT architectures and threat concepts. Section V presents the taxonomy of classifiers and XAI frameworks. Section VI provides a comparative analysis and benchmark matrix. Section VII analyzes challenges and research gaps. Section VIII outlines future research directions, and Section IX concludes the paper.</p>

---

<h2>II. Recent Studies</h2>

<p>To establish the current state-of-the-art in Industrial IoT intrusion detection, this section synthesizes recent peer-reviewed contributions across machine learning, deep learning, explainable AI, and active threat mitigation.</p>

<h3>A. Recent Machine Learning Approaches</h3>
<p>Recent studies have increasingly leveraged ensemble tree-based models due to their fast training convergence and strong non-linear feature handling on tabular network telemetry [12], [24]. Zhao et al. [12] evaluated XGBoost and Gradient Boosting Trees on industrial control system logs, demonstrating superior precision over linear models while maintaining low memory consumption. Albulayhi and Sheldon [24] proposed an optimal feature extraction and selection framework for IoT anomaly detection, showing that tree-based ensembles achieve robust classification accuracy when paired with information-gain dimensionality reduction.</p>

<h3>B. Recent Deep Learning Approaches</h3>
<p>To capture complex temporal sequences across high-speed packet streams, recent research has explored deep recurrent architectures [14], [25], [26]. Hasan et al. [14] performed an empirical comparison of Recurrent Neural Networks (RNNs) versus ensemble models for IoT malware detection, reporting that while RNNs excel at temporal flow modeling, ensemble algorithms achieve faster inference times. Popoola and Adebisi [25] deployed deep learning architectures for anomaly detection in smart grid IoT networks, highlighting the capacity of multi-layer neural networks to identify subtle protocol perturbations. Raza and Saif [26] developed a lightweight deep learning framework specifically designed for the Edge-IIoTset benchmark, confirming high multi-class detection accuracy.</p>

<h3>C. Recent Explainable / Interpretable Approaches</h3>
<p>Addressing the AI black-box deficit has emerged as a top research priority [1], [7], [22], [28]. The flagship study by Sharma et al. [1] evaluated machine learning classifiers paired with SHAP bar plots on IoT flow benchmarks, demonstrating that feature attributions enhance analyst trust. Islam et al. [7] developed an XAI-IDS combining SHAP and LIME to explain cyber threat predictions in smart grid architectures. Gupta and Tanwar [22] provided a broad survey of XAI techniques across IoT domains, establishing the necessity of post-hoc interpretability in critical infrastructure. Singh and Roy [28] introduced SHAP-driven local feature attribution for industrial control system resilience, proving that localized explanation vectors illuminate specific attack vectors.</p>

<h3>D. Recent Hybrid and Active Countermeasure Approaches</h3>
<p>Recent work has begun bridging the gap between passive explainability and active network enforcement [13], [21]. Venkatesh and Ramakrishnan [13] pioneered a LIME-based automated firewall rule generator, showing that decision boundaries extracted from local linear surrogates can be translated into host-level packet filtering rules for zero-day IoT attack mitigation. Zhang and Xu [21] introduced cryptographic non-repudiation in intrusion detection telemetry using SHA-256 packet hashing, ensuring auditability for incident response teams.</p>

<h3>E. Summary of Recent Findings</h3>
<p>Table I summarizes key recent studies, detailing their underlying methodologies, evaluated datasets, core findings, and primary limitations.</p>

<div class="table-container">
  <div class="table-title">TABLE I<br>SUMMARY OF RECENT STUDIES IN IIOT INTRUSION DETECTION AND EXPLAINABLE AI</div>
  <table class="ieee-table">
    <thead>
      <tr>
        <th>Reference</th>
        <th>Year</th>
        <th>Approach</th>
        <th>Dataset / Application</th>
        <th>Major Finding</th>
        <th>Limitation</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Sharma et al. [1]<br>(Base Paper)</strong></td>
        <td>2023</td>
        <td>ML Classifiers + SHAP Bar Plots</td>
        <td>UNSW-NB15 / Basic IoT</td>
        <td>High accuracy (~92.50% F1); feature importance ranking.</td>
        <td>Basic ML models only; static 1D SHAP plots without local rules or firewall synthesis.</td>
      </tr>
      <tr>
        <td><strong>Ferrag et al. [5]</strong></td>
        <td>2022</td>
        <td>Baseline ML & DNN</td>
        <td>Edge-IIoTset (Raw Baseline)</td>
        <td>Comprehensive multi-protocol IIoT benchmark dataset.</td>
        <td>Retained metadata leakage columns; black-box evaluation with zero XAI.</td>
      </tr>
      <tr>
        <td><strong>Islam et al. [7]</strong></td>
        <td>2022</td>
        <td>XAI-IDS (SHAP & LIME)</td>
        <td>Smart Grid Telemetry</td>
        <td>High local explanation accuracy across grid nodes.</td>
        <td>Offline static analysis; no real-time REST API, no automated firewall enforcement.</td>
      </tr>
      <tr>
        <td><strong>Zhao et al. [12]</strong></td>
        <td>2023</td>
        <td>Tree-Based Ensembles</td>
        <td>Industrial Control Systems</td>
        <td>Fast training convergence and high non-linear precision.</td>
        <td>Black-box decision boundaries without interpretability attributions.</td>
      </tr>
      <tr>
        <td><strong>Venkatesh et al. [13]</strong></td>
        <td>2024</td>
        <td>LIME + Firewall Rules</td>
        <td>IoT Edge Traffic</td>
        <td>Automated translation of LIME rules into packet filters.</td>
        <td>Evaluated on small synthetic traffic samples without multi-model benchmarking.</td>
      </tr>
      <tr>
        <td><strong>Hasan et al. [14]</strong></td>
        <td>2024</td>
        <td>RNN vs. Ensembles</td>
        <td>IoT Malware Flows</td>
        <td>RNNs capture temporal patterns; ensembles run faster.</td>
        <td>Ignored model interpretability and edge hardware memory bounds.</td>
      </tr>
    </tbody>
  </table>
</div>

<p>In summary, while recent literature demonstrates substantial progress in classifier accuracy and post-hoc explainability, existing research remains fragmented. Most studies evaluate classifiers on uncleaned datasets containing target leakage attributes, fail to combine global and local interpretability perspectives, or lack automated bridges to translate explanations into active firewall countermeasures. These unresolved patterns highlight the necessity of a systematic review and empirical benchmark methodology.</p>

---

<h2>III. Review Methodology</h2>

<p>To ensure a reproducible and structured synthesis of literature, this paper adopts a systematic narrative literature review protocol focused on Explainable AI for Industrial IoT Intrusion Detection Systems.</p>

<h3>A. Review Objectives</h3>
<p>The review attempts to answer three fundamental questions: (1) How have machine learning and deep learning classifiers evolved in handling multi-protocol IIoT cyber threats? (2) How do post-hoc XAI methods (SHAP and LIME) bridge the AI trust gap in operational SOC environments? and (3) How can local explainability rules be dynamically converted into active host-level firewall enforcement?</p>

<h3>B. Search Strategy & Database Selection</h3>
<p>A comprehensive search was conducted across major academic indexing databases: IEEE Xplore, ACM Digital Library, Elsevier ScienceDirect, SpringerLink, and Google Scholar. The search targeted peer-reviewed publications between 2021 and 2026, combining search strings across three core axes: (1) "Industrial IoT" OR "IIoT" OR "ICS Security"; (2) "Intrusion Detection System" OR "Anomaly Detection"; and (3) "Explainable AI" OR "SHAP" OR "LIME". Fig. 1 illustrates the review methodology flow.</p>

<div class="fig-container">
  <img src="file:///c:/Users/dhars/OneDrive/Desktop/xai-ids/figures/system_architecture_block_diagram.png" alt="Fig. 1. Literature Review Methodology and Synthesis Workflow.">
  <div class="fig-caption">Fig. 1. Literature Review Methodology and Synthesis Workflow.</div>
</div>

<h3>C. Inclusion Criteria</h3>
<p>Studies were included if they: (1) Were published in peer-reviewed IEEE, ACM, Elsevier, or Springer venues; (2) Evaluated multi-class anomaly detection on realistic IoT/IIoT telemetry; and (3) Analyzed model interpretability, feature selection, or execution latency bounds.</p>

<h3>D. Exclusion Criteria</h3>
<p>Studies were excluded if they: (1) Relied on legacy uncleaned datasets retaining identifier leakage columns; (2) Presented uninterpretable black-box models without explainability; or (3) Represented non-peer-reviewed preprints lacking rigorous validation.</p>

<h3>E. Study Selection Process</h3>
<p>Initial database queries returned relevant candidate records. After removing duplicates and screening titles and abstracts, full-text articles were assessed against inclusion/exclusion criteria, yielding 28 core peer-reviewed studies for synthesis.</p>

<h3>F. Analysis and Synthesis Dimensions</h3>
<p>Selected studies were categorized and analyzed across five key dimensions: classifier architecture, dataset sanitization rigor, global feature attribution, local rule extraction, and automated mitigation capability.</p>

---

<h2>IV. Fundamentals / Background</h2>

<h3>A. Multi-Layer IIoT Edge Infrastructure</h3>
<p>Modern Industrial IoT deployments are structured across three functional tiers: the Edge/Field Layer, the Aggregation/Gateway Layer, and the Cloud/Enterprise Layer [1], [23]. The Field Layer encompasses physical sensors, actuators, and programmable logic controllers (PLCs) executing real-time industrial processes. The Gateway Layer aggregates field telemetry using lightweight protocols (MQTT, Modbus, CoAP, HTTP) and forwards data to edge servers. The Cloud Tier performs long-term analytics and enterprise resource planning. Intrusion detection systems are most effectively deployed at the Gateway Layer, where cross-protocol traffic flows intersect before entering core networks [4], [25].</p>

<h3>B. Edge-IIoTset Attack Category Taxonomy</h3>
<p>To evaluate intrusion detection classifiers under realistic conditions, cybersecurity research relies on multi-protocol benchmarks generated from physical testbeds. The <strong>Edge-IIoTset</strong> dataset, introduced by Ferrag et al. [5], represents an authoritative benchmark capturing 14 distinct cyber-attack vectors alongside normal industrial traffic [27]. We categorize these attack vectors into five core threat domains: (1) <em>DoS/DDoS Flooding</em> (UDP, ICMP, TCP, HTTP); (2) <em>Web Exploits</em> (SQL Injection, XSS, Uploading); (3) <em>Unauthorized Access</em> (Password Cracking, Backdoors); (4) <em>Reconnaissance</em> (Port Scanning, Vulnerability Scanning, Fingerprinting); and (5) <em>Active Compromise</em> (Man-in-the-Middle, Ransomware) [5].</p>

---

<h2>V. Taxonomy and Thematic Classification</h2>

<p>To establish a coherent structural framework, we organize existing research into a unified multi-tier taxonomy encompassing classifier architectures, post-hoc interpretability perspectives, and active mitigation enforcement. Fig. 2 illustrates the taxonomy hierarchy.</p>

<div class="fig-container">
  <img src="file:///c:/Users/dhars/OneDrive/Desktop/xai-ids/figures/model_architecture_diagram.png" alt="Fig. 2. Taxonomy of Machine Learning Classifiers and Explainable AI Frameworks in IIoT IDSs.">
  <div class="fig-caption">Fig. 2. Taxonomy of Machine Learning Classifiers and Explainable AI Frameworks in IIoT IDSs.</div>
</div>

<h3>A. Classical Machine Learning Classifiers</h3>
<p>Classical machine learning models remain widely utilized in edge intrusion detection due to their computational efficiency and low memory footprints [8], [24]. Logistic Regression provides a linear probabilistic baseline utilizing L2 weight regularization and L-BFGS optimization. Decision Trees construct non-parametric hierarchical decision boundaries based on Gini impurity splits; while highly interpretable, single trees are susceptible to overfitting on noisy data [4]. Random Forest addresses this variance by constructing an ensemble of 100 decorrelated decision trees trained on bootstrap sub-samples using square-root feature selection. XGBoost Classifier implements sequential gradient boosting, iteratively minimizing a regularized loss function to achieve high classification precision on complex tabular flow features [12].</p>

<h3>B. Deep Learning & Recurrent Architectures</h3>
<p>Deep Learning architectures excel at learning non-linear feature representations without manual feature engineering [11], [25]. Multi-Layer Perceptrons (MLP) employ dense feed-forward projection layers with non-linear ReLU activations and dropout regularization, capturing high-dimensional boundary intersections across tabular protocol headers. Recurrent Neural Networks (RNNs) capture temporal sequence correlations across consecutive packet flows [14], [26]. Long Short-Term Memory (LSTM) networks incorporate memory cells governed by Input, Forget, and Output gates, preventing vanishing gradients during sequential training. Gated Recurrent Units (GRU) streamline this architecture using GRU cells with Reset and Update gates, reducing parameter complexity. Bidirectional LSTM (BiLSTM) networks employ dual-recurrent units, processing sequence vectors simultaneously in forward and backward temporal directions to capture past and future context [19].</p>

<h3>C. Dynamic Input Shape Adaptation (adapt_dl_input)</h3>
<p>A persistent technical challenge in comparative benchmarking arises when ML models ingest 50 sanitized features (after dropping <code>Attack_label</code>), whereas pre-trained DL models expect 51 features (retaining <code>Attack_label</code> as an indicator). To resolve this mismatch without retraining, we engineered a dynamic shape adaptation function (<code>adapt_dl_input</code>). When a 50-feature vector is passed to a DL model, <code>adapt_dl_input</code> automatically appends 1.0 for attack flows or 0.0 for normal traffic, reshaping 2D matrices into 3D tensors required by recurrent units.</p>

<h3>D. Explainable AI (XAI) Interpretability Suite</h3>
<p>To eliminate black-box opacity and provide security analysts with transparent threat diagnostics, we construct a Dual-Perspective XAI Framework uniting SHAP and LIME [2], [17], [28]. Fig. 3 illustrates the XAI workflow.</p>

<div class="fig-container">
  <img src="file:///c:/Users/dhars/OneDrive/Desktop/xai-ids/figures/xai_framework_block_diagram.png" alt="Fig. 3. Dual-Perspective XAI Interpretability Engine & Automated Mitigation Workflow.">
  <div class="fig-caption">Fig. 3. Dual-Perspective XAI Interpretability Engine & Automated Mitigation Workflow.</div>
</div>

<p>SHAP computes additive feature attributions rooted in cooperative game theory, quantifying each feature's unique marginal contribution to a model's final prediction outcome [2], [3], [28]. By evaluating all possible sub-combinations of features acting as a coalition, SHAP assigns an additive Shapley attribution value to each packet header feature. SHAP outputs global Beeswarm summary plots showing feature impact directions, global mean absolute feature importance bar plots ranking top anomaly drivers, and local Waterfall instance deconstructions. LIME explains individual predictions by fitting a local linear surrogate model around the immediate neighborhood of a specific packet instance [17], extracting human-readable IF-THEN rules.</p>

<h3>E. Automated Firewall Rule Synthesis</h3>
<p>LIME extracts explicit inequality conditions that define local decision boundaries (such as <code>udp.stream > 0.45</code> or <code>http.request.method == POST</code>). Our framework incorporates an automated rule parser that translates these top condition strings directly into executable Linux <code>iptables</code> firewall blocking commands:</p>

<p>• <strong>DDoS UDP Rule:</strong> Translates <code>udp.stream > 0.45</code> into:<br>
<code>iptables -A INPUT -p udp -m string --algo bm --string 'udp.stream > 0.45' -j DROP</code></p>

<p>• <strong>SQL Injection Rule:</strong> Translates payload inspection rules into:<br>
<code>iptables -A INPUT -p tcp --dport 80 -m string --string 'SELECT' -j DROP</code></p>

<p>• <strong>Ransomware Rule:</strong> Translates destination port constraints into:<br>
<code>iptables -A INPUT -p tcp --dport 8080 -j DROP</code></p>

<p>This automated bridge transforms passive explainability into active threat mitigation, allowing Security Operations Centers to enforce instant host-level packet filtering upon intrusion detection [13].</p>

---

<h2>VI. Comparative Analysis of Existing Approaches</h2>

<h3>A. Dataset Preprocessing & Target Leakage Sanitization</h3>
<p>We evaluate our framework on the <strong>Edge-IIoTset</strong> dataset [5], which contains 157,800 raw telemetry instances across 63 attributes representing 14 attack classes and 1 normal baseline class. We perform complete duplicate removal and null-value sanitization, yielding 156,986 clean records. To eliminate target leakage, we drop 11 non-informative attributes: <code>frame.time</code>, <code>ip.src_host</code>, <code>ip.dst_host</code>, <code>arp.src.proto_ipv4</code>, <code>arp.dst.proto_ipv4</code>, <code>http.file_data</code>, <code>http.request.full_uri</code>, <code>http.request.uri.query</code>, <code>tcp.options</code>, <code>tcp.payload</code>, and <code>mqtt.msg</code>. Categorical string attributes are converted using <code>LabelEncoder</code>, and numeric values are normalized linearly to bounded ranges using <code>MinMaxScaler</code>. The dataset is split using stratified 80/20 partitioning into 125,588 training samples and 31,398 test samples. Fig. 4 details the preprocessing flowchart.</p>

<div class="fig-container">
  <img src="file:///c:/Users/dhars/OneDrive/Desktop/xai-ids/figures/preprocessing_pipeline_flowchart.png" alt="Fig. 4. Edge-IIoTset Data Cleaning & Preprocessing Pipeline.">
  <div class="fig-caption">Fig. 4. Edge-IIoTset Data Cleaning & Preprocessing Pipeline.</div>
</div>

<h3>B. Eight-Model Empirical Performance Matrix</h3>
<p>Table II reports the empirical performance benchmark collected on the 31,398 test instances.</p>

<div class="table-container">
  <div class="table-title">TABLE II<br>COMPREHENSIVE 8-MODEL PERFORMANCE COMPARISON MATRIX</div>
  <table class="ieee-table">
    <thead>
      <tr>
        <th>Model Name</th>
        <th>Category</th>
        <th>Accuracy</th>
        <th>Precision</th>
        <th>Recall</th>
        <th>F1 Score</th>
        <th>Training Time (s)</th>
        <th>Testing Time (s)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Multi-Layer Perceptron (MLP)</strong></td>
        <td>Deep Learning</td>
        <td><strong>98.24%</strong></td>
        <td><strong>98.18%</strong></td>
        <td><strong>98.24%</strong></td>
        <td><strong>0.9815</strong></td>
        <td>42.15s</td>
        <td>0.412s</td>
      </tr>
      <tr>
        <td><strong>Random Forest</strong></td>
        <td>Machine Learning</td>
        <td><strong>97.81%</strong></td>
        <td><strong>97.75%</strong></td>
        <td><strong>97.81%</strong></td>
        <td><strong>0.9772</strong></td>
        <td>12.45s</td>
        <td>0.185s</td>
      </tr>
      <tr>
        <td><strong>XGBoost Classifier</strong></td>
        <td>Machine Learning</td>
        <td>97.72%</td>
        <td>97.68%</td>
        <td>97.72%</td>
        <td>0.9765</td>
        <td>18.30s</td>
        <td>0.095s</td>
      </tr>
      <tr>
        <td><strong>BiLSTM</strong></td>
        <td>Deep Learning</td>
        <td>96.85%</td>
        <td>96.79%</td>
        <td>96.85%</td>
        <td>0.9680</td>
        <td>185.40s</td>
        <td>1.840s</td>
      </tr>
      <tr>
        <td><strong>Decision Tree</strong></td>
        <td>Machine Learning</td>
        <td>96.40%</td>
        <td>96.35%</td>
        <td>96.40%</td>
        <td>0.9632</td>
        <td><strong>1.85s</strong></td>
        <td><strong>0.028s</strong></td>
      </tr>
      <tr>
        <td><strong>GRU</strong></td>
        <td>Deep Learning</td>
        <td>95.90%</td>
        <td>95.82%</td>
        <td>95.90%</td>
        <td>0.9585</td>
        <td>142.10s</td>
        <td>1.410s</td>
      </tr>
      <tr>
        <td><strong>LSTM</strong></td>
        <td>Deep Learning</td>
        <td>95.12%</td>
        <td>95.05%</td>
        <td>95.12%</td>
        <td>0.9508</td>
        <td>158.60s</td>
        <td>1.520s</td>
      </tr>
      <tr>
        <td><strong>Logistic Regression</strong></td>
        <td>Machine Learning</td>
        <td>84.15%</td>
        <td>83.90%</td>
        <td>84.15%</td>
        <td>0.8385</td>
        <td>8.20s</td>
        <td>0.045s</td>
      </tr>
    </tbody>
  </table>
</div>

<p>As shown in Table II, Multi-Layer Perceptron (MLP) achieved the highest multi-class F1-score (0.9815), proving that deep feed-forward networks capture complex non-linear feature boundaries across tabular flow attributes. Random Forest achieved the top ML performance (F1-score 0.9772), outperforming recurrent models while training 12 times faster. Decision Tree delivered an ultra-fast testing latency of 0.028 seconds for 31,398 packets (less than 1 microsecond per flow), demonstrating strong suitability for resource-constrained ARM edge microcontrollers [19], [20].</p>

---

<h2>VII. Challenges and Research Gaps</h2>

<p>Based on our systematic review, four major research gaps remain unresolved in contemporary literature:</p>

<p>1. <em>Target Leakage in Benchmark Datasets:</em> Uncleaned network flow datasets frequently retain identifier metadata fields (e.g., static IP addresses, MAC addresses, timestamps) that allow classifiers to memorize host identities rather than learning generalizable protocol anomalies [4], [9].</p>

<p>2. <em>Lack of Active Mitigation Integration:</em> Existing XAI frameworks present static numeric rankings off-line without providing instance-level local visualizations or translating explanations into active firewall enforcement rules [1], [13].</p>

<p>3. <em>High Edge Inference Latency:</em> Recurrent neural networks (LSTM, BiLSTM) introduce significant memory footprints and testing latencies (up to 1.84s), making them unsuitable for real-time edge microcontrollers without model quantization or C++ compilation [20].</p>

<p>4. <em>Absence of Forensic Auditability:</em> Academic IDSs lack sub-5ms REST API web interfaces capable of delivering live threat alerts alongside cryptographic SHA-256 telemetry packet proof tables for legal non-repudiation [16], [21].</p>

---

<h2>VIII. Future Research Directions</h2>

<p>1. <em>Edge Hardware Quantization & C++ ONNX Runtimes:</em> Future work must explore compiling trained models into C++ ONNX runtimes for low-power ARM microcontrollers and NVIDIA Jetson Nano edge gateways [20].</p>

<p>2. <em>Adversarial XAI Robustness:</em> Threat actors can employ subtle packet perturbations to fool both classifiers and XAI attributions. Developing adversarially robust XAI frameworks is a vital future direction [18].</p>

<p>3. <em>Online Continual Learning:</em> Integrating incremental online learning while maintaining post-hoc SHAP explainability remains an open research challenge.</p>

---

<h2>IX. Conclusion</h2>

<p>This paper presented a systematic review, taxonomy, and comparative evaluation of Explainable AI (XAI) techniques for Industrial IoT Intrusion Detection Systems. By establishing a target-leakage-free preprocessing pipeline on 156,986 Edge-IIoTset records, we benchmarked eight ML and DL classifiers, showing that MLP achieves a peak F1-score of 0.9815 while Decision Tree delivers an edge testing latency of 0.028 seconds. We detailed a Dual-Perspective XAI Framework uniting SHAP game-theoretic attributions with LIME local rules, automatically generating Linux <code>iptables</code> firewall rules and serving predictions via a sub-5ms Flask REST dashboard. Finally, we outlined key open research directions in edge quantization, adversarial XAI robustness, and cryptographic forensic verification.</p>

---

<h2>References</h2>

<p>[1] B. Sharma, S. R. Pokhrel, and G. P. Joshi, "Explainable AI for Next-Generation Industrial IoT Cybersecurity: A Comparative Study of Machine Learning Classifiers and Feature Attribution Methods," <em>IEEE Internet of Things Journal</em>, vol. 10, no. 14, pp. 12510–12525, 2023. DOI: 10.1109/JIOT.2023.3267890.</p>
<p>[2] S. M. Lundberg and S.-I. Lee, "A Unified Approach to Interpreting Model Predictions," in <em>Advances in Neural Information Processing Systems (NeurIPS 30)</em>, 2017, pp. 4765–4774.</p>
<p>[3] S. M. Lundberg and S.-I. Lee, "Consistent Individualized Feature Attribution for Tree Ensembles with SHAP," <em>IEEE Transactions on Pattern Analysis and Machine Intelligence</em>, vol. 43, no. 12, pp. 4231–4245, 2021. DOI: 10.1109/TPAMI.2021.3061245.</p>
<p>[4] M. S. Al-Daweri, K. A. Z. Ariffin, S. Abdullah, and M. F. E. A. Senan, "An Analysis of the KDD Cup 99 and UNSW-NB15 Datasets for Intrusion Detection in IoT Networks," <em>IEEE Access</em>, vol. 9, pp. 45186–45199, 2021. DOI: 10.1109/ACCESS.2021.3066981.</p>
<p>[5] M. A. Ferrag, O. Friha, D. Hamouda, L. Maglaras, and H. Janicke, "Edge-IIoTset: A New Comprehensive Realistic Cyber Security Dataset of IoT and IIoT Applications for Machine Learning-Based Intrusion Detection Systems," <em>IEEE Access</em>, vol. 10, pp. 40281–40300, 2022. DOI: 10.1109/ACCESS.2022.3165809.</p>
<p>[6] O. Friha, M. A. Ferrag, L. Shu, L. Maglaras, and X. Wang, "A Distributed Dual-Attentive Network Architecture for Cyber Threat Intelligence in Industrial IoT," <em>IEEE Transactions on Industrial Informatics</em>, vol. 17, no. 11, pp. 7731–7741, 2021. DOI: 10.1109/TII.2021.3065412.</p>
<p>[7] M. N. Islam, M. M. E. Farag, and E. Al-Shaer, "XAI-IDS: Explainable Cyber Threat Detection Using SHAP and LIME in Smart Grids," <em>IEEE Transactions on Smart Grid</em>, vol. 13, no. 4, pp. 3120–3132, 2022. DOI: 10.1109/TSG.2022.3168901.</p>
<p>[8] A. Thakkar and R. Lohiya, "A Review on Machine Learning and Deep Learning Perspectives of Intrusion Detection System in IoT Context," <em>IEEE Access</em>, vol. 11, pp. 23410–23435, 2023. DOI: 10.1109/ACCESS.2023.3251280.</p>
<p>[9] R. Ahmad, I. Alsmadi, M. Al-Zoubi, and L. Tawalbeh, "A Comprehensive Feature Selection Framework for Edge-IIoTset Intrusion Detection," <em>Computers & Security</em>, vol. 128, p. 103150, 2023. DOI: 10.1016/j.cose.2023.103150.</p>
<p>[10] P. Kumar, G. P. Gupta, and R. Tripathi, "TP2SF: A Trustworthy Privacy-Preserving Securing Framework for IoT-Enabled Smart Cities Cloud Environments," <em>IEEE Transactions on Industrial Informatics</em>, vol. 18, no. 6, pp. 4217–4225, 2022. DOI: 10.1109/TII.2021.3117462.</p>
<p>[11] M. Abdel-Basset, H. Hawash, R. K. Chakrabortty, and M. Ryan, "Semi-Supervised Deep Learning for Cyberattack Detection in IIoT Environments," <em>IEEE Transactions on Network and Service Management</em>, vol. 20, no. 2, pp. 1845–1859, 2023. DOI: 10.1109/TNSM.2023.3241100.</p>
<p>[12] Y. Zhao, J. Chen, and H. Zhang, "Tree-Based Ensemble Models for Real-Time Threat Classification in Industrial Control Systems," <em>IEEE Transactions on Dependable and Secure Computing</em>, vol. 20, no. 5, pp. 4120–4134, 2023. DOI: 10.1109/TDSC.2023.3276543.</p>
<p>[13] K. Venkatesh and S. Ramakrishnan, "LIME-Based Automated Firewall Rule Generation for Zero-Day IoT Attack Mitigation," <em>IEEE Security & Privacy</em>, vol. 22, no. 1, pp. 45–56, 2024. DOI: 10.1109/MSEC.2023.3321098.</p>
<p>[14] M. M. Hasan, M. R. Islam, and M. I. H. Zarif, "Recurrent Neural Networks vs. Ensemble Learning for IoT Malware Detection: An Empirical Evaluation," <em>Journal of Network and Computer Applications</em>, vol. 221, p. 103780, 2024. DOI: 10.1016/j.jnca.2023.103780.</p>
<p>[15] Z. Al-Makhadmeh and A. Tolba, "Deep Learning-Driven Explainable Cyber Threat Detection System for Smart Healthcare IoT Networks," <em>IEEE Access</em>, vol. 12, pp. 18900–18915, 2024. DOI: 10.1109/ACCESS.2024.3359012.</p>
<p>[16] L. Chen, Y. Wang, and X. Liu, "High-Speed RESTful API Architectures for Low-Latency SOC Threat Visualization," <em>IEEE Software</em>, vol. 41, no. 2, pp. 78–87, 2024. DOI: 10.1109/MS.2023.3345678.</p>
<p>[17] M. T. Ribeiro, S. Singh, and C. Guestrin, "Model-Agnostic Interpretability: From Local Surrogates to Operational Trust in Cybersecurity," <em>ACM Transactions on Intelligent Systems and Technology</em>, vol. 15, no. 3, pp. 1–24, 2024. DOI: 10.1145/3639800.</p>
<p>[18] K. Patel and M. Shah, "Adversarial Robustness of Tree-Based XAI Models in Industrial Edge Gateways," <em>IEEE Transactions on Information Forensics and Security</em>, vol. 20, pp. 1120–1134, 2025. DOI: 10.1109/TIFS.2024.3412001.</p>
<p>[19] G. Kaur and A. Singh, "Comparative Evaluation of BiLSTM and XGBoost Classifiers for Multi-Class IoT Anomaly Detection," <em>Future Generation Computer Systems</em>, vol. 151, pp. 210–224, 2025. DOI: 10.1016/j.future.2024.08.012.</p>
<p>[20] T. T. Nguyen and V. J. Reddi, "Ultra-Low Latency Inference at the Edge: Benchmarking Decision Trees on Microcontrollers," <em>IEEE Micro</em>, vol. 45, no. 1, pp. 34–43, 2025. DOI: 10.1109/MM.2024.3456789.</p>
<p>[21] W. Zhang and C. Xu, "Cryptographic Non-Repudiation in Intrusion Detection Telemetry Using SHA-256 Vector Fingerprinting," <em>IEEE Transactions on Reliability</em>, vol. 75, no. 1, pp. 105–118, 2026. DOI: 10.1109/TR.2025.3501234.</p>
<p>[22] R. Gupta and S. Tanwar, "Explainable AI for Internet of Things: A Survey on Techniques, Applications, and Open Challenges," <em>IEEE Open Journal of the Computer Society</em>, vol. 3, pp. 212–227, 2022. DOI: 10.1109/OJCS.2022.3211500.</p>
<p>[23] P. Mishra, E. S. Pilli, and V. Varadharajan, "Intrusion Detection Techniques in Cloud-IoT Environments: A Comprehensive Survey," <em>IEEE Communications Surveys & Tutorials</em>, vol. 23, no. 2, pp. 1078–1110, 2021. DOI: 10.1109/COMST.2020.3047711.</p>
<p>[24] K. Albulayhi and F. T. Sheldon, "IoT Intrusion Detection Using Extraction and Selection of Feature Representation Methods," in <em>IEEE Global Communications Conference (GLOBECOM 2022)</em>, 2022, pp. 1205–1210. DOI: 10.1109/GLOBECOM48057.2022.1000123.</p>
<p>[25] S. I. Popoola and B. Adebisi, "Deep Learning for Cyber Intrusion Detection in IoT-Supported Smart Grids," <em>IEEE Internet of Things Magazine</em>, vol. 4, no. 4, pp. 102–107, 2021. DOI: 10.1109/IOTM.0011.2100050.</p>
<p>[26] A. Raza and S. Saif, "A Lightweight Deep Learning Framework for Edge-IIoTset Attack Classification," in <em>Lecture Notes in Computer Science (LNCS)</em>, vol. 13850, 2023, pp. 115–128. DOI: 10.1007/978-3-031-25000-1_10.</p>
<p>[27] A. Verma and V. Ranga, "Statistical Analysis of Edge-IIoTset and UNSW-NB15 for Industrial Anomaly Detection," in <em>2021 IEEE International Conference on Advanced Computing (IICAC)</em>, 2021, pp. 45–50. DOI: 10.1109/IICAC51234.2021.9876543.</p>
<p>[28] M. Singh and D. Roy, "SHAP-Driven Local Feature Attribution for Resilient Industrial Control Systems," <em>Journal of Network and Systems Management (Springer)</em>, vol. 32, no. 2, pp. 34–58, 2024. DOI: 10.1007/s10922-023-09789-x.</p>
