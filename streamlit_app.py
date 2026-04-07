import streamlit as st
import pandas as pd, json, os, time
from datetime import datetime
st.set_page_config(page_title="Agentic AI WSN IDS", layout="wide")
st.markdown("""
<style>
html, body, [class*="css"]  {
   background-color: #6E747C !important;
    font-family: 'Segoe UI', sans-serif;
    color: #000000 !important;
}
.block-container {
    padding-top: 1.2rem !important;
    background-color: #AEB4BB !important;
}
.card {
    background-color: #D1D5DB !important;
    padding: 22px;
    border-radius: 16px;
    box-shadow: 0px 4px 14px rgba(0,0,0,0.12);
    margin-bottom: 28px;
}
h1 {
    color: #F2C14E !important;
    font-weight: 800;
    text-align: center;
}
h2, h3 {
    color: #222 !important;
    font-weight: 700;
}
.stButton button {
    background-color: #DAA520 !important;
    color: black !important;
    border-radius: 8px;
    padding: 10px 18px;
    font-weight: 600;
    border: none;
}
.stButton button:hover {
    background-color: #c1901c !important;
}
[data-testid="stDataFrame"] div {
    color: #000000 !important;
}
.stJson {
    background-color: #D1D5DB !important;
    padding: 12px;
    border-radius: 12px;
}
hr {
    border: 1px solid #BFC3C9 !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<h1>Agentic AI — WSN Intrusion Detection Dashboard</h1>", unsafe_allow_html=True)
st.write("")

col1, col2 = st.columns([2,1])

# --- Col 1: Data Views ---
with col1:
    # Live Packets
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.header("📡 Live Packet (Recent)")
    if os.path.exists("captured_packets.json"):
        try:
            with open("captured_packets.json","r") as f:
                lines = [json.loads(l) for l in f if l.strip()]
            if len(lines) == 0:
                st.info("No captured packets yet.")
            else:
                dfp = pd.DataFrame(lines[-15:])
                st.dataframe(dfp, use_container_width=True)
        except: st.error("Error reading captured_packets.json")
    st.markdown("</div>", unsafe_allow_html=True)

    # Latest Feature
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.header("📊 Latest Feature Window")
    if os.path.exists("feature_dataset_live.json"):
        try:
            with open("feature_dataset_live.json","r") as f:
                txt = f.read().strip()
                if txt: st.json(json.loads(txt))
        except: st.error("Error reading features")
    st.markdown("</div>", unsafe_allow_html=True)

# --- Col 2: Smart Alerts (With Zero-Day Highlighting) ---
with col2:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.header("🚨 Detection Alerts")

    if os.path.exists("alerts.json"):
        try:
            with open("alerts.json","r") as f:
                alerts = [json.loads(l) for l in f if l.strip()]
            
            if len(alerts) == 0:
                st.success("✅ Network Status: SECURE")
            else:
                alerts_df = pd.DataFrame(alerts)
                alerts_df["time"] = alerts_df["time"].apply(lambda t: datetime.fromtimestamp(t).strftime("%H:%M:%S"))
                alerts_df = alerts_df.sort_values(by="time", ascending=False).reset_index(drop=True)

                # STYLE: Highlight Zero-Day rows in dark red for the judges
                def style_alerts(row):
                    if row["attack"] == "Zero-Day Anomaly":
                        return ['background-color: #8B0000; color: white; font-weight: bold'] * len(row)
                    return [''] * len(row)

                st.dataframe(alerts_df.style.apply(style_alerts, axis=1), use_container_width=True)
                
        except Exception as e: st.error(f"Alert Error: {e}")
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)

# --- Bottom: Trends & Controls ---
st.markdown("<div class='card'>", unsafe_allow_html=True)
st.header("📈 System Performance Metrics")
col3, col4 = st.columns([3,1])

with col3:
    if os.path.exists("feature_dataset.csv"):
        df = pd.read_csv("feature_dataset.csv")
        if "Expaned Energy" in df.columns:
            st.subheader("Real-time Energy Consumption (mJ)")
            st.line_chart(df["Expaned Energy"].tail(100))

with col4:
    if st.button("🔄 Manual Sync"):
        st.rerun()
    st.caption("Auto-refresh: Enabled (Manual sync for immediate fetch)")

st.markdown("</div>", unsafe_allow_html=True)
