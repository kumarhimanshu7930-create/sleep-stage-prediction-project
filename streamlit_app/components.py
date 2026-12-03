import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# --------------------------------
# SLEEP STAGE COLORS
# --------------------------------

STAGE_COLORS = {
    "Wake": "#FF6B6B",
    "NREM": "#477BFF",
    "Sleep": "#477BFF",
    "REM": "#A78BFA",
}


# --------------------------------
# HEADER
# --------------------------------


def show_header(title, description):
    st.title(title)
    st.caption(description)


# --------------------------------
# SLEEP METRICS
# --------------------------------


def show_metrics(df):

    total = len(df)

    stages = df["predicted_stage"].astype(str).str.strip()

    wake = (stages == "Wake").sum()
    nrem = stages.isin(["NREM", "Sleep"]).sum()
    rem = (stages == "REM").sum()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Epochs", total)
    c2.metric("Wake Epochs", wake)
    c3.metric("NREM / Sleep Epochs", nrem)
    c4.metric("REM Epochs", rem)


# --------------------------------
# SLEEP STAGE DISTRIBUTION
# --------------------------------


def stage_distribution(df):

    counts = df["predicted_stage"].astype(str).str.strip().value_counts().reset_index()

    counts.columns = ["Stage", "Epochs"]

    fig = px.pie(
        counts,
        names="Stage",
        values="Epochs",
        hole=0.60,
        color="Stage",
        color_discrete_map=STAGE_COLORS,
        title="Sleep Stage Distribution",
    )

    fig.update_traces(textinfo="label+percent")

    fig.update_layout(
        height=400,
        template="plotly_dark",
        paper_bgcolor="#0E1117",
        plot_bgcolor="#0E1117",
    )

    return fig


# --------------------------------
# SLEEP TIMELINE
# --------------------------------


def sleep_timeline(df):

    plot_df = df.copy()

    stage_numbers = {
        "NREM": 0,
        "Sleep": 0,
        "REM": 1,
        "Wake": 2,
    }

    plot_df["stage_number"] = (
        plot_df["predicted_stage"].astype(str).str.strip().map(stage_numbers)
    )

    plot_df = plot_df.dropna(subset=["minutes", "stage_number"])

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=plot_df["minutes"],
            y=plot_df["stage_number"],
            mode="lines",
            line=dict(
                shape="hv",
                width=3,
                color="#477BFF",
            ),
            fill="tozeroy",
            fillcolor="rgba(71,123,255,0.12)",
            text=plot_df["predicted_stage"],
            hovertemplate=(
                "Time: %{x:.1f} minutes" "<br>Stage: %{text}" "<extra></extra>"
            ),
        )
    )

    fig.update_layout(
        title="Sleep Stage Timeline",
        xaxis_title="Minutes from recording start",
        yaxis=dict(
            tickvals=[0, 1, 2],
            ticktext=["NREM / Sleep", "REM", "Wake"],
            range=[-0.5, 2.5],
        ),
        template="plotly_dark",
        paper_bgcolor="#0E1117",
        plot_bgcolor="#0E1117",
        height=420,
    )

    return fig


# --------------------------------
# HEART RATE CHART
# --------------------------------


def heart_rate_chart(df):

    plot_df = df.dropna(subset=["seconds", "heart_rate_bpm"]).copy()

    plot_df["minutes"] = plot_df["seconds"] / 60

    fig = px.line(
        plot_df,
        x="minutes",
        y="heart_rate_bpm",
        markers=True,
        color="predicted_stage",
        color_discrete_map=STAGE_COLORS,
        title="Heart Rate During Recording",
    )

    fig.update_layout(
        xaxis_title="Minutes",
        yaxis_title="Heart Rate (BPM)",
        template="plotly_dark",
        paper_bgcolor="#0E1117",
        plot_bgcolor="#0E1117",
        height=420,
    )

    return fig


# --------------------------------
# MOVEMENT CHART
# --------------------------------


def movement_chart(df):

    fig = go.Figure()

    columns = [
        "acceleration_x_g",
        "acceleration_y_g",
        "acceleration_z_g",
    ]

    for column in columns:

        if column in df.columns:

            fig.add_trace(
                go.Scatter(
                    x=df["seconds"],
                    y=df[column],
                    mode="lines",
                    name=column,
                )
            )

    fig.update_layout(
        title="Three-Axis Accelerometer Analysis",
        xaxis_title="Seconds",
        yaxis_title="Acceleration (g)",
        template="plotly_dark",
        paper_bgcolor="#0E1117",
        plot_bgcolor="#0E1117",
        height=420,
    )

    return fig
