import streamlit as st
from components import (
    show_header,
    show_metrics,
    sleep_timeline,
    stage_distribution,
)

st.set_page_config(
    page_title="Sleep Stage Analysis",
    page_icon="🌙",
    layout="wide",
)


show_header(
    "Sleep Stage Analysis",
    "Understand your predicted sleep-stage patterns",
)


if st.session_state.get("sleep_data") is None:

    st.warning("First upload your sensor data on the Home page.")

    st.stop()


df = st.session_state.sleep_data.copy()


# --------------------------------
# SLEEP METRICS
# --------------------------------

st.subheader("Sleep Summary")

show_metrics(df)


# --------------------------------
# STAGE DISTRIBUTION
# --------------------------------

st.subheader("Sleep Stage Distribution")

st.plotly_chart(
    stage_distribution(df),
    use_container_width=True,
)


# --------------------------------
# SLEEP TIMELINE
# --------------------------------

st.subheader("Sleep Timeline")

st.plotly_chart(
    sleep_timeline(df),
    use_container_width=True,
)


# --------------------------------
# STAGE-WISE SUMMARY
# --------------------------------

st.subheader("Stage-wise Summary")

summary = (
    df.groupby("predicted_stage")
    .agg(
        Epochs=("seconds", "count"),
        Duration_Minutes=(
            "seconds",
            lambda x: len(x) * 30 / 60,
        ),
    )
    .reset_index()
)

st.dataframe(
    summary,
    use_container_width=True,
    hide_index=True,
)
