# 🛡️ Zetheta On-Chain Ponzi Detection Engine

## 🚀 Overview
The **Zetheta Ponzi Detection Engine** is a full-stack fraud detection system designed to identify **Ponzi-like structures in blockchain transactions**.

It combines:
- 🔗 **Graph Theory** (transaction topology)
- 📊 **Financial Heuristics** (yield sustainability, concentration)
- 🧠 **Explainable Risk Scoring**

and presents results through an **interactive Streamlit dashboard**.

---

## 🎯 Problem Statement
Ponzi schemes in decentralized ecosystems often:
- Use **new investor funds to pay existing investors**
- Show **high concentration of funds in a few wallets**
- Create **circular transactions** to fake activity

This project detects such patterns using **on-chain transaction analysis**.

---

## 🧠 Approach

### 🔗 1. Graph-Based Modeling
- Transactions modeled as a **Directed Graph (DiGraph)**
- Nodes → Wallets  
- Edges → Transactions  

### 📊 2. Multi-Signal Fraud Detection

| Signal | Description |
|------|------------|
| **Sustainability** | Detects payout dependency on new deposits |
| **Concentration** | Identifies capital concentration in top wallets |
| **Topology** | Detects circular transaction loops |
| **Hub Detection** | Identifies central controlling wallets |

---

## ⚙️ Features

✅ Graph-based fraud detection using NetworkX  
✅ Explainable risk scoring (0–100 scale)  
✅ Circular transaction detection  
✅ Wallet concentration analysis  
✅ Interactive Streamlit dashboard  
✅ Executive audit-style reporting  
✅ CSV upload support for custom datasets  
✅ Downloadable JSON report  

---

## 🖥️ Dashboard Preview

The Streamlit dashboard provides:

- 📊 Risk Score & Risk Level  
- 🚩 Detailed Findings  
- 📝 Executive Summary  
- 🕸️ Network Topology (transaction table)  
- 📂 CSV Upload for custom analysis  

---

## 📊 Sample Output
===========================================
ZETHETA AUDIT REPORT | 2026-03-30 12:52

FINAL RISK SCORE: 100/100
RISK LEVEL : CRITICAL

EXECUTIVE SUMMARY:
The system exhibits strong Ponzi-like characteristics due to high dependency
on new capital, centralized fund control, and circular transaction behavior.

DETAILED FINDINGS:
[!] Sustainability Risk: 100.00% (Payouts dependent on new deposits)
[!] Concentration Risk: 97.74% of capital controlled by top 3 wallets
[!] Topological Risk: 1 circular transaction loop(s) detected
[!] Hub Risk: Wallet 'Alpha_Vault' acts as a central collection node

Total Wallets Analyzed : 7
Total Transactions : 7

----------------------------------------------------------------------------

---

## 🧪 Test Case

The system is validated using simulated data inspired by real-world Ponzi schemes like **:contentReference[oaicite:0]{index=0}**.

---

## 🛠️ Tech Stack

- **Python**
- **NetworkX** (Graph Analysis)
- **Streamlit** (Dashboard UI)
- **Pandas** (Data handling)
- **JSON** (Audit logs)

---

## ▶️ How to Run

### 1. Clone Repository
```bash
git clone https://github.com/your-username/ponzi-detection.git
cd ponzi-detection

📂 Project StructureS
ponzi-detection/
│── app3.py              # Streamlit dashboard
│── main.py              # Detection engine
│── README.md            # Documentation
│── requirements.txt     # Dependencies