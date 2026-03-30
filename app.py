import streamlit as st
import pandas as pd
import networkx as nx
from datetime import datetime

# --- EMERGENCY IMPORT CHECK ---
try:
    from detection import ZethetaPonziEngine
except ImportError:
    st.error("### ❌ Critical Error: 'detection.py' not found!")
    st.info("Ensure your logic file is named exactly **detection.py** and is in the same folder as this script.")
    st.stop()

# --- Page Configuration ---
st.set_page_config(page_title="Zetheta Ponzi Detector", layout="wide", initial_sidebar_state="expanded")

# --- Dashboard Header ---
st.title("🛡️ On-Chain Ponzi Detection Dashboard")
st.markdown("---")

# --- Mock Data (The Ledger) ---
raw_transactions = [
    {"from": "Retail_1", "to": "Alpha_Vault", "amount": 1000},
    {"from": "Retail_2", "to": "Alpha_Vault", "amount": 1500},
    {"from": "Retail_3", "to": "Alpha_Vault", "amount": 2000},
    {"from": "Retail_4", "to": "Beta_Mixer", "amount": 500},
    {"from": "Alpha_Vault", "to": "Early_Investor", "amount": 3200}, 
    {"from": "Early_Investor", "to": "Retail_1", "amount": 200},    
    {"from": "Beta_Mixer", "to": "Alpha_Vault", "amount": 450},     
]

# --- Engine Execution ---
@st.cache_data
def run_analysis(data):
    engine = ZethetaPonziEngine()
    engine.ingest_data(data)
    return engine.run_diagnostics()

try:
    report = run_analysis(raw_transactions)
except Exception as e:
    st.error(f"### ⚠️ Engine Failure: {e}")
    st.stop()

# --- Top Level Metrics ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Risk Score", f"{report['score']}/100")
col2.metric("Risk Level", report['level'])
col3.metric("Nodes", report['metadata']['wallets'])
col4.metric("Edges", report['metadata']['transactions'])

st.markdown("### 📝 Executive Summary")
st.info("The analyzed network exhibits high-risk characteristics, including centralized capital collection and circular flow patterns typical of automated Ponzi schemes.")

# --- Analysis Split View ---
left, right = st.columns([1, 1])

with left:
    st.subheader("🚩 Forensic Findings")
    for finding in report['findings']:
        st.warning(f"**Alert:** {finding}")
    
    # Download Button
    st.download_button(
        label="📥 Export Audit Log (JSON)",
        data=str(report),
        file_name=f"zetheta_audit_{datetime.now().strftime('%Y%m%d')}.json",
        mime="application/json"
    )

with right:
    st.subheader("🕸️ Transaction Ledger")
    df = pd.DataFrame(raw_transactions)
    st.dataframe(df, use_container_width=True, hide_index=True)

st.divider()
st.caption(f"Zetheta Forensic Engine v1.0 | Analysis Timestamp: {report['metadata']['timestamp']}")