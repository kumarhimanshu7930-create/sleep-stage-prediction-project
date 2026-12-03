import pandas as pd
import streamlit as st

from components import (
    movement_chart,
    show_header,
)

st.set_page_config(
    page_title="Movement Analytics",
    page_icon="📈",
    layout="wide",
)


# --------------------------------
# HEADER
# --------------------------------

show_header(
    "Movement Analytics",
    "Explore body movement using three-axis accelerometer data",
)


# --------------------------------
# CHECK SESSION DATA
# --------------------------------

if st.session_state.get("sleep_data") is None:

    st.warning("First upload your sensor data on the Home page.")

    st.stop()


df = st.session_state.sleep_data.copy()


# --------------------------------
# VALIDATE COLUMNS
# --------------------------------

columns = [
    "acceleration_x_g",
    "acceleration_y_g",
    "acceleration_z_g",
]


if not set(columns).issubset(df.columns):

    st.error("Required acceleration columns are missing.")

    st.stop()


# --------------------------------
# CLEAN MOVEMENT DATA
# --------------------------------

for column in columns:

    df[column] = pd.to_numeric(
        df[column],
        errors="coerce",
    )


df = df.dropna(
    subset=columns,
    how="all",
).copy()


if df.empty:

    st.error("No valid movement measurements found.")

    st.stop()


# --------------------------------
# MOVEMENT SUMMARY
# --------------------------------

st.subheader("Movement Summary")

c1, c2, c3, c4 = st.columns(4)


c1.metric(
    "X-Axis Mean",
    f"{df['acceleration_x_g'].mean():.4f} g",
)


c2.metric(
    "Y-Axis Mean",
    f"{df['acceleration_y_g'].mean():.4f} g",
)


c3.metric(
    "Z-Axis Mean",
    f"{df['acceleration_z_g'].mean():.4f} g",
)


c4.metric(
    "Valid Records",
    len(df),
)


# --------------------------------
# MOVEMENT GRAPH
# --------------------------------

st.subheader("Three-Axis Movement Analysis")

st.plotly_chart(
    movement_chart(df),
    use_container_width=True,
)


# --------------------------------
# MOVEMENT RECORDS
# --------------------------------

# View records
with st.expander("View first 5 Movements Records"):
    st.dataframe(df.head(), use_container_width=True, hide_index=True)
