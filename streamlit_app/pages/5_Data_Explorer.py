import streamlit as st

from components import show_header

st.set_page_config(
    page_title="Data Explorer",
    page_icon="📊",
    layout="wide",
)


show_header(
    "Sleep Data Explorer",
    "Explore, filter and export your prediction records",
)


if st.session_state.get("sleep_data") is None:

    st.warning("First upload your sensor data on the Home page.")

    st.stop()


df = st.session_state.sleep_data.copy()


# --------------------------------
# FILTER
# --------------------------------

st.subheader("Filter Predictions")

available_stages = sorted(df["predicted_stage"].dropna().unique().tolist())

stages = st.multiselect(
    "Select sleep stages",
    options=available_stages,
    default=available_stages,
)


filtered = df[df["predicted_stage"].isin(stages)]


# --------------------------------
# RECORD COUNT
# --------------------------------

st.metric(
    "Filtered Records",
    len(filtered),
)


# --------------------------------
# DATA TABLE
# --------------------------------

st.subheader("Prediction Records")

st.dataframe(
    filtered,
    use_container_width=True,
    hide_index=True,
)


# --------------------------------
# EXPORT
# --------------------------------

st.subheader("Export Records")

col1, col2 = st.columns(2)


with col1:

    csv = filtered.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇️ Download CSV",
        data=csv,
        file_name="sleep_prediction_records.csv",
        mime="text/csv",
        use_container_width=True,
    )


with col2:

    json_data = filtered.to_json(
        orient="records",
        indent=4,
    )

    st.download_button(
        "⬇️ Download JSON",
        data=json_data,
        file_name="sleep_prediction_records.json",
        mime="application/json",
        use_container_width=True,
    )
