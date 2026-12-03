import plotly.express as px
import streamlit as st
from components import show_header

st.set_page_config(page_title="Sleep Stages", page_icon="💤", layout="wide")

show_header("Sleep Stage Analysis", "Explore your predicted sleep-stage patterns")

if st.session_state.get("sleep_data") is None:
    st.warning("First upload your sensor data on the Home page.")
    st.stop()

df = st.session_state.sleep_data

# Stage-wise summary
summary = df.groupby("predicted_stage").agg(Epochs=("seconds", "count")).reset_index()

summary["Duration (Hours)"] = (summary["Epochs"] / 120).round(2)

summary["Percentage (%)"] = (summary["Epochs"] / len(df) * 100).round(2)

# Duration comparison
st.subheader("Sleep Stage Duration Comparison")

fig = px.bar(
    summary,
    x="Duration (Hours)",
    y="predicted_stage",
    orientation="h",
    text="Duration (Hours)",
    title="Time Spent in Each Sleep Stage",
)

fig.update_layout(
    xaxis_title="Duration (Hours)", yaxis_title="Sleep Stage", showlegend=False
)

st.plotly_chart(fig, use_container_width=True)

# Statistics
st.subheader("Stage-wise Statistics")

st.dataframe(summary, use_container_width=True, hide_index=True)
