# 🛡 AI Enhanced Intrusion Detection System

## 📌 Project Overview

The **AI Enhanced Intrusion Detection System (IDS)** is a Machine Learning-based Cyber Security solution designed to detect malicious network activities and identify potential cyber attacks in real time.

This project leverages the **Random Forest Classification Algorithm** trained on the **NSL-KDD Dataset** to analyze network traffic features and classify them as either:

* ✅ Normal Traffic
* 🚨 Attack Traffic

The application is developed using **Python, Flask, Scikit-learn, HTML, CSS, and Bootstrap**, providing an interactive web dashboard for threat analysis and security monitoring.

---

## 🎯 Objectives

* Detect suspicious network behavior using Machine Learning.
* Classify network traffic into normal and malicious categories.
* Provide real-time threat analysis through a web interface.
* Demonstrate the application of Artificial Intelligence in Cyber Security.
* Improve network security monitoring and threat awareness.

---

## 🚀 Features

### 🔹 AI-Powered Threat Detection

Uses a trained Random Forest model to identify cyber threats from network traffic data.

### 🔹 Real-Time Analysis

Users can enter network parameters and instantly receive detection results.

### 🔹 Threat Classification

Classifies traffic as:

* Normal Traffic
* Intrusion Detected

### 🔹 Risk Assessment

Provides risk levels such as:

* LOW Risk
* HIGH Risk

### 🔹 Threat Analysis Dashboard

Displays:

* Detection Status
* Risk Level
* Threat Type
* Recommendations
* Detection Time
* Model Accuracy

### 🔹 Modern Cyber Security UI

Professional dark-themed dashboard inspired by modern SOC (Security Operations Center) platforms.

---

## 🏗 System Architecture

Network Traffic Data
↓
Feature Extraction
↓
Random Forest Model
↓
Prediction Engine
↓
Threat Analysis Dashboard
↓
Security Recommendations

---

## 🧠 Machine Learning Model

### Algorithm Used

* Random Forest Classifier

### Why Random Forest?

* High Accuracy
* Handles Large Datasets Efficiently
* Robust Against Overfitting
* Suitable for Multi-Class Classification
* Excellent Performance on NSL-KDD Dataset

---

## 📊 Dataset

### NSL-KDD Dataset

The project uses the NSL-KDD intrusion detection dataset containing network traffic records with multiple features.

### Dataset Information

* Total Features: 43
* Multiple Attack Categories
* Balanced and Improved Version of KDD Cup 99 Dataset
* Widely Used for IDS Research

---

## 🛠 Technologies Used

### Programming Language

* Python 3.x

### Machine Learning

* Scikit-learn
* Pandas
* NumPy
* Joblib

### Web Framework

* Flask

### Frontend

* HTML5
* CSS3
* Bootstrap 5

### Development Tools

* VS Code
* Jupyter Notebook

---

## 📂 Project Structure

AI-Enhanced-IDS/

├── app.py

├── src/

│ └── main.py

├── models/

│ ├── ids_model.pkl

│ ├── protocol_encoder.pkl

│ ├── service_encoder.pkl

│ └── flag_encoder.pkl

├── templates/

│ ├── index.html

│ └── result.html

├── static/

├── dataset/

├── requirements.txt

└── README.md

---

## ⚙ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/AI-Enhanced-IDS.git
cd AI-Enhanced-IDS
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python app.py
```

### Open Browser

```text
http://127.0.0.1:5000
```

---

## 🧪 Sample Test Cases

### Normal Traffic

| Parameter         | Value |
| ----------------- | ----- |
| Duration          | 0     |
| Source Bytes      | 500   |
| Destination Bytes | 1000  |

Expected Result:

```text
NORMAL TRAFFIC
Risk Level: LOW
```

---

### Attack Traffic

| Parameter         | Value  |
| ----------------- | ------ |
| Duration          | 5      |
| Source Bytes      | 200000 |
| Destination Bytes | 800000 |

Expected Result:

```text
ATTACK DETECTED
Risk Level: HIGH
```

---

## 📈 Model Performance

| Metric    | Value         |
| --------- | ------------- |
| Algorithm | Random Forest |
| Accuracy  | 99.85%        |
| Features  | 43            |
| Dataset   | NSL-KDD       |

---

## 🔒 Cyber Security Benefits

* Early Threat Detection
* Network Monitoring
* Intrusion Prevention Support
* Security Awareness
* AI-Based Decision Making
* Reduced Manual Monitoring Effort

---

## 🔮 Future Enhancements

* Deep Learning-Based Detection
* Real-Time Packet Capture
* Live Network Monitoring
* SIEM Integration
* Threat Intelligence Feeds
* Attack Visualization Dashboard
* Cloud Deployment
* Email Alert System

---

## 👩‍💻 Developer

**Sayali Balasaheb Sutar**

B.Tech – Artificial Intelligence & Machine Learning

Specialization Areas:

* Artificial Intelligence
* Machine Learning
* Cyber Security
* Computer Vision
* Data Science

---

## 📜 License

This project is developed for educational and academic purposes.

---

## ⭐ Acknowledgements

* NSL-KDD Dataset
* Scikit-learn Community
* Flask Framework
* Bootstrap Framework
* Open Source Cyber Security Research Community

---

### "Securing Networks Through Artificial Intelligence and Machine Learning."
