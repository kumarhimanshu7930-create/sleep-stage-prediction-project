import streamlit as st
import requests
import pandas as pd
from io import BytesIO


@st.cache_resource
def get_api_session():
    return requests.Session()


@st.cache_data(ttl=300)
def load_sensor_csv(file_bytes):
    return pd.read_csv(BytesIO(file_bytes))


def check_api_connection(api_url):
    try:
        response = get_api_session().get(f"{api_url}/", timeout=10)
        response.raise_for_status()
        return True

    except requests.RequestException:
        return False


def send_prediction(api_url, heart_data, motion_data):
    payload = {"heart": heart_data, "motion": motion_data}

    response = get_api_session().post(f"{api_url}/predict", json=payload, timeout=120)

    response.raise_for_status()
    return response.json()
