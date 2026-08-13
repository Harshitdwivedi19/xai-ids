# 📊 Dataset Setup Guide (Edge-IIoTset)

This directory hosts the **Edge-IIoTset** dataset used for training, evaluating, and explaining the intrusion detection models in this project.

Due to GitHub's file size limits (the raw dataset is **~11.24 GB**), the large CSV files are excluded from Git version control via `.gitignore`.

---

## 📥 Dataset Download Links

You can download the official dataset from either of the following public repositories:

1. 🌐 **Kaggle**: [Edge-IIoTset Cyber Security Dataset of IoT & IIoT](https://www.kaggle.com/datasets/mohamedabdelatif/edgeiiotset-cyber-security-dataset-of-iot-iiot)
2. 📄 **IEEE DataPort**: [Edge-IIoTset: A New Comprehensive Realistic Cyber Security Dataset of IoT and IIoT Applications](https://ieee-dataport.org/documents/edge-iiotset-cyber-security-dataset-iot-and-iiot-applications)

---

## 📂 Required Folder Structure

After downloading, extract the dataset files so that your local folder structure matches the following tree:

```text
dataset/
├── README.md                                  # (This guide)
└── Edge-IIoTset dataset/
    └── Selected dataset for ML and DL/
        └── ML-EdgeIIoT-dataset.csv           # Main 14-attack IoT telemetry CSV file
```

---

## 🛡️ Telemetry & Attack Classes Covered

The `ML-EdgeIIoT-dataset.csv` contains high-dimensional network flow telemetry across **15 distinct target classes**:

| Class Type | Target Label | Description |
| :--- | :--- | :--- |
| **Benign** | `Normal` | Standard legitimate IoT sensor and telemetry traffic |
| **Denial of Service** | `DDoS_UDP`, `DDoS_ICMP`, `DDoS_TCP`, `DDoS_HTTP` | Volumetric flood attacks targeting gateway bandwidth and socket buffers |
| **Database & Web** | `SQL_injection`, `XSS`, `Uploading` | Web application exploits, parameter tampering, and webshell uploads |
| **Malware & RAT** | `Ransomware`, `Backdoor` | File encryption telemetry and remote access Trojan command-and-control streams |
| **Reconnaissance** | `Vulnerability_scanner`, `Port_Scanning`, `Fingerprinting` | Automated probing for exposed ports and OS vulnerabilities |
| **Credential & Network**| `Password`, `MITM` | Brute-force SSH/HTTP logins and Dynamic ARP poisoning eavesdropping |

---

## 🚀 Verification

Once placed in the directory above, verify that the dataset path matches [`src/config.py`](file:///D:/xai-ids/src/config.py) and test loading by running:

```bash
python -c "from src.preprocess import load_and_preprocess_ml; print('Dataset ready!')"
```
