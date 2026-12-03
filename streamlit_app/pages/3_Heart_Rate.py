import pandas as pd
import streamlit as st
from components import heart_rate_chart, show_header

# Page configuration
st.set_page_config(page_title="Heart Rate Analytics", page_icon="❤️", layout="wide")

# Header
show_header("Heart Rate Analytics", "Explore heart rate measurements during sleep")

# Check prediction data
if "sleep_data" not in st.session_state or st.session_state.sleep_data is None:
    st.warning("First upload your CSV files and run prediction on the Home page.")
    st.stop()

# Get data
df = st.session_state.sleep_data.copy()

# Check required columns
required_columns = ["seconds", "heart_rate_bpm"]

missing = [col for col in required_columns if col not in df.columns]

if missing:
    st.error(f"Missing columns: {missing}")
    st.stop()

# Convert to numeric
df["seconds"] = pd.to_numeric(df["seconds"], errors="coerce")
df["heart_rate_bpm"] = pd.to_numeric(df["heart_rate_bpm"], errors="coerce")

# Remove missing values
df = df.dropna(subset=required_columns)

if df.empty:
    st.error("No valid heart rate data available.")
    st.stop()

# Sort data
df = df.sort_values("seconds")

# Heart rate metrics
st.subheader("Heart Rate Summary")

col1, col2, col3 = st.columns(3)

col1.metric("Average Heart Rate", f"{df['heart_rate_bpm'].mean():.1f} BPM")

col2.metric("Minimum Heart Rate", f"{df['heart_rate_bpm'].min():.1f} BPM")

col3.metric("Maximum Heart Rate", f"{df['heart_rate_bpm'].max():.1f} BPM")

# Heart rate graph from Components.py
st.plotly_chart(heart_rate_chart(df), use_container_width=True)

# View records
with st.expander("View first 5 Heart Rate Records"):
    st.dataframe(df.head(), use_container_width=True, hide_index=True)
