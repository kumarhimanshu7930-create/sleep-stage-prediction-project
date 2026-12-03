import os

import pandas as pd
import streamlit as st
from api import (
    check_api_connection,
    load_sensor_csv,
    send_prediction,
)

from components import show_header

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="SleepSense | Home",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded",
)


# --------------------------------
# SESSION STATE
# --------------------------------

if "sleep_data" not in st.session_state:
    st.session_state.sleep_data = None

if "api_result" not in st.session_state:
    st.session_state.api_result = None


# --------------------------------
# SIDEBAR
# --------------------------------

st.sidebar.title("🌚 SleepSense")

st.sidebar.caption("Wearable Sleep Analytics Platform")

api_url = st.sidebar.text_input(
    "FastAPI Backend URL",
    value=os.getenv("API_URL", "http://127.0.0.1:8000"),
).rstrip("/")


if st.sidebar.button(
    "Check API Connection",
    use_container_width=True,
):

    if check_api_connection(api_url):
        st.sidebar.success("API Connected")
    else:
        st.sidebar.error("API Unavailable")


st.sidebar.divider()

st.sidebar.info(
    "Upload your wearable sensor recordings " "to generate sleep-stage predictions."
)


# --------------------------------
# HEADER
# --------------------------------

show_header(
    "🌙 SleepSense",
    "Your personal wearable sleep analytics platform",
)

st.write(
    "Upload heart-rate and motion recordings "
    "to analyze your sleep patterns using machine learning."
)


# --------------------------------
# FILE UPLOAD
# --------------------------------

st.subheader("Upload Sensor Data")

col1, col2 = st.columns(2)

with col1:

    heart_file = st.file_uploader(
        "Heart Rate CSV",
        type=["csv"],
        key="heart_upload",
    )

with col2:

    motion_file = st.file_uploader(
        "Motion CSV",
        type=["csv"],
        key="motion_upload",
    )


# --------------------------------
# PREDICTION
# --------------------------------

if heart_file is not None and motion_file is not None:

    try:

        heart_df = load_sensor_csv(heart_file.getvalue())

        motion_df = load_sensor_csv(motion_file.getvalue())

        required_heart = [
            "seconds",
            "heart_rate_bpm",
        ]

        required_motion = [
            "seconds",
            "acceleration_x_g",
            "acceleration_y_g",
            "acceleration_z_g",
        ]

        if not set(required_heart).issubset(heart_df.columns):

            st.error("Heart CSV has missing columns.")

            st.stop()

        if not set(required_motion).issubset(motion_df.columns):

            st.error("Motion CSV has missing columns.")

            st.stop()

        if (
            heart_df[required_heart].isna().any().any()
            or motion_df[required_motion].isna().any().any()
        ):

            st.error("Please remove missing sensor values.")

            st.stop()

        if not pd.api.types.is_numeric_dtype(
            heart_df["seconds"]
        ) or not pd.api.types.is_numeric_dtype(motion_df["seconds"]):

            st.error("Seconds columns must contain numeric values.")

            st.stop()

        st.success("Both sensor files uploaded successfully.")

        # --------------------------------
        # PREVIEW
        # --------------------------------

        with st.expander("Preview Uploaded Data"):

            st.write("Heart Rate Data")

            st.dataframe(
                heart_df.head(),
                use_container_width=True,
            )

            st.write("Motion Data")

            st.dataframe(
                motion_df.head(),
                use_container_width=True,
            )

        # --------------------------------
        # PREDICT
        # --------------------------------

        if st.button(
            "🚀 Predict My Sleep Stages",
            type="primary",
            use_container_width=True,
        ):

            with st.spinner("Predicting sleep stages..."):

                heart_data = heart_df[required_heart].to_dict(orient="records")

                motion_data = motion_df[required_motion].to_dict(orient="records")

                result = send_prediction(
                    api_url,
                    heart_data,
                    motion_data,
                )

                epochs = result["epochs"]

                stages = result["predicted_stages"]

                if len(epochs) != len(stages):

                    raise ValueError("Epoch count does not match predicted stages.")

                # --------------------------------
                # PREDICTION DATAFRAME
                # --------------------------------

                prediction_df = pd.DataFrame(
                    {
                        "seconds": epochs,
                        "predicted_stage": stages,
                    }
                )

                prediction_df["seconds"] = pd.to_numeric(
                    prediction_df["seconds"],
                    errors="raise",
                )

                # --------------------------------
                # CREATE 30-SECOND EPOCH KEYS
                # --------------------------------

                prediction_df["epoch"] = (prediction_df["seconds"] // 30) * 30

                heart_df = heart_df.copy()

                motion_df = motion_df.copy()

                heart_df["epoch"] = (heart_df["seconds"] // 30) * 30

                motion_df["epoch"] = (motion_df["seconds"] // 30) * 30

                # --------------------------------
                # HEART RATE PER EPOCH
                # --------------------------------

                heart_epoch = (
                    heart_df.groupby("epoch")["heart_rate_bpm"].mean().reset_index()
                )

                # --------------------------------
                # MOVEMENT PER EPOCH
                # --------------------------------

                motion_epoch = (
                    motion_df.groupby("epoch")[required_motion[1:]].mean().reset_index()
                )

                # --------------------------------
                # MERGE DATA
                # --------------------------------

                prediction_df = prediction_df.merge(
                    heart_epoch,
                    on="epoch",
                    how="left",
                )

                prediction_df = prediction_df.merge(
                    motion_epoch,
                    on="epoch",
                    how="left",
                )

                prediction_df["minutes"] = prediction_df["seconds"] / 60

                # --------------------------------
                # SAVE RESULTS
                # --------------------------------

                st.session_state.sleep_data = prediction_df

                st.session_state.api_result = result

            st.success(
                f"Prediction completed! " f"{len(prediction_df)} epochs analyzed."
            )

            st.toast(
                "Your sleep analysis is ready!",
                icon="👍🏼",
            )

            st.info(
                "Open Sleep Overview, Heart Rate, Movement "
                "or Data Explorer from the sidebar."
            )

    except Exception as e:

        st.error(f"Prediction failed: {e}")


else:

    st.info(
        "Upload both heart-rate and motion CSV files " "to begin your sleep analysis."
    )


# --------------------------------
# EXISTING RESULTS STATUS
# --------------------------------

if st.session_state.sleep_data is not None:

    st.divider()

    st.success(
        "Sleep prediction data is available. "
        "Visit the analytics pages to explore your results."
    )

    st.caption(f"Total predicted epochs: " f"{len(st.session_state.sleep_data)}")
