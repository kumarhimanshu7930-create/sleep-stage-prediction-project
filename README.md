# Sleep Stage Prediction API

<p align="center">
  <a href="https://www.python.org/">
    <img src="https://img.shields.io/badge/Python-3.11%2B-blue?logo=python&logoColor=white" alt="Python">
  </a>
  <a href="https://fastapi.tiangolo.com/">
    <img src="https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white" alt="FastAPI">
  </a>
  <a href="https://catboost.ai/">
    <img src="https://img.shields.io/badge/CatBoost-Orange" alt="CatBoost">
  </a>
  <a href="https://www.mysql.com/">
    <img src="https://img.shields.io/badge/MySQL-4479A1?logo=mysql&logoColor=white" alt="MySQL">
  </a>
  <a href="https://streamlit.io/">
    <img src="https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit">
  </a>
  <a href="https://www.docker.com/">
    <img src="https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white" alt="Docker">
  </a>
  <a href="https://docs.docker.com/compose/">
    <img src="https://img.shields.io/badge/Docker_Compose-2496ED?logo=docker&logoColor=white" alt="Docker Compose">
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT License">
  </a>
  <img src="https://img.shields.io/badge/Status-Development-yellow" alt="Development Status">
</p>

<p align="center">
  <b>A machine learning-based sleep stage prediction system using wearable heart rate and motion data.</b>
</p>

A machine learning-based sleep stage prediction system that uses wearable heart rate and motion data to predict sleep stages. The trained CatBoost model is integrated with FastAPI and MySQL to provide predictions through a REST API and store prediction records.

---

## 🔗 Quick Links

| Resource | Link |
|---|---|
| GitHub Repository | [View Source Code](https://github.com/kumarhimanshukr30/sleep-stage-prediction-project) |
| Frontend Docker Image | [sleepsense-frontend](https://hub.docker.com/r/himanshukr30/sleepsense-frontend) |
| Backend Docker Image | [sleepsense-backend](https://hub.docker.com/r/himanshukr30/sleepsense-backend) |
| Dataset | [PhysioNet – SleepAccel](https://physionet.org/content/sleep-accel/1.0.0/) |
| API Framework | [FastAPI Documentation](https://fastapi.tiangolo.com/) |
| Interactive API Documentation | [Scalar](https://github.com/scalar/scalar) |
| Containerization | [Docker Documentation](https://docs.docker.com/) |
| License | [MIT License](LICENSE) |

> **Note:** The Scalar link above is the project's documentation tool. The running API documentation is available at `http://localhost:8000/scalar` after starting the application.

---

## 📑 Table of Contents

- [Overview](#overview)
- [Dataset](#dataset)
- [Machine Learning Pipeline](#machine-learning-pipeline)
  - [Data Preprocessing](#1-data-preprocessing)
  - [Feature Engineering](#2-feature-engineering)
  - [Model Training and Evaluation](#3-model-training-and-evaluation)
- [Technology Stack](#technology-stack)
- [Docker Deployment](#docker-deployment)
  - [Docker Hub Images](#docker-hub-images)
  - [Running with Docker Compose](#running-the-application-using-docker-compose)
  - [Access the Application](#access-the-application)
- [Project Structure](#project-structure)
- [Installation and Setup](#installation-and-setup)
- [API Documentation](#api-documentation)
- [Model Deployment](#model-deployment)
- [Model Limitations](#model-limitations)
- [Future Improvements](#future-improvements)
- [Dataset Reference](#dataset-reference)
- [Resources and Documentation](#resources-and-documentation)
- [Author](#author)

---

## Overview

This project develops an end-to-end machine learning pipeline for sleep stage prediction using physiological and movement data collected from a wrist-worn wearable device.

The system includes:

- Data preprocessing and feature engineering using Python.
- Sleep stage classification using CatBoost.
- Participant-wise model validation to evaluate generalization across individuals.
- FastAPI integration for real-time prediction requests.
- MySQL database integration for storing prediction records.
- Scalar for interactive API documentation.
- Docker containerization for the frontend and backend application.

## Dataset

**SleepAccel – Motion and heart rate from a wrist-worn wearable and labeled sleep from polysomnography (Version 1.0.0).**

- Source: [PhysioNet – SleepAccel](https://physionet.org/content/sleep-accel/1.0.0/)
- Wearable device: Apple Watch.
- Data includes heart rate, acceleration, step count and sleep-stage labels.
- Final selected dataset: 31 participants.
- Reference sleep-stage labels are obtained from polysomnography (PSG).

The raw dataset is processed to create features suitable for supervised machine learning.

## Machine Learning Pipeline

### 1. Data Preprocessing

- Load and process raw wearable and sleep-label data.
- Align physiological and motion measurements using timestamps.
- Convert observations into 30-second epochs.
- Handle missing values and prepare classification labels.

### 2. Feature Engineering

Features are extracted from heart rate and accelerometer measurements, including:

- Heart rate statistical features.
- Accelerometer X, Y and Z statistical features.
- Acceleration magnitude.
- Rolling-window statistics.
- Lag features.
- Motion-related features.

Rolling and lag features are constructed using past observations to avoid future-data leakage.

### 3. Model Training and Evaluation

- Algorithm: CatBoost Classifier.
- Framework: Scikit-learn and CatBoost.
- Validation: Stratified Group K-Fold.
- Grouping: Participant ID.
- Evaluation: Classification metrics and confusion matrix.

The model is evaluated using participant-wise validation to assess its ability to generalize to unseen participants.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | [Python](https://www.python.org/) |
| Data Processing | [Pandas](https://pandas.pydata.org/), [NumPy](https://numpy.org/) |
| Machine Learning | [CatBoost](https://catboost.ai/), [Scikit-learn](https://scikit-learn.org/) |
| Model Persistence | [Joblib](https://joblib.readthedocs.io/) |
| API | [FastAPI](https://fastapi.tiangolo.com/) |
| API Documentation | [Scalar](https://github.com/scalar/scalar) |
| Database | [MySQL](https://www.mysql.com/) |
| Database ORM | [SQLModel](https://sqlmodel.tiangolo.com/), [SQLAlchemy](https://www.sqlalchemy.org/) |
| Environment Management | Python venv, [python-dotenv](https://pypi.org/project/python-dotenv/) |
| Containerization | [Docker](https://www.docker.com/), [Docker Compose](https://docs.docker.com/compose/) |
| Development | [Jupyter Notebook](https://jupyter.org/), [VS Code](https://code.visualstudio.com/), [Git](https://git-scm.com/), [GitHub](https://github.com/) |

## Docker Deployment

The application is containerized using Docker with separate containers for the Streamlit frontend and FastAPI backend.

Both Docker images are publicly available on Docker Hub.

### Docker Hub Images

**Frontend – Streamlit**

[![Frontend Docker Image](https://img.shields.io/badge/Docker_Hub-Frontend-2496ED?logo=docker&logoColor=white)](https://hub.docker.com/r/himanshukr30/sleepsense-frontend)

[Docker Hub: sleepsense-frontend](https://hub.docker.com/r/himanshukr30/sleepsense-frontend)

```bash
docker pull himanshukr30/sleepsense-frontend:latest
```

**Backend – FastAPI**

[![Backend Docker Image](https://img.shields.io/badge/Docker_Hub-Backend-2496ED?logo=docker&logoColor=white)](https://hub.docker.com/r/himanshukr30/sleepsense-backend)

[Docker Hub: sleepsense-backend](https://hub.docker.com/r/himanshukr30/sleepsense-backend)

```bash
docker pull himanshukr30/sleepsense-backend:latest
```

### Running the Application Using Docker Compose

Docker Compose manages both frontend and backend containers through a shared Docker network.

<details>
<summary><b>Step 1 – Clone the Repository</b></summary>

```bash
git clone https://github.com/kumarhimanshukr30/sleep-stage-prediction-project.git

cd sleep-stage-prediction-project
```

</details>

<details>
<summary><b>Step 2 – Configure Environment Variables</b></summary>

Create a `.env` file in the project root and configure your MySQL database credentials.

```env
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_HOST=host.docker.internal
DB_PORT=3306
DB_NAME=sleep_stage_db
```

Make sure MySQL is running and the `sleep_stage_db` database exists.

**Important:** Do not upload your `.env` file or database credentials to GitHub.

</details>

<details>
<summary><b>Step 3 – Configure Docker Compose</b></summary>

To use the published Docker Hub images instead of building images locally, configure your `docker-compose.yml` as follows:

```yaml
services:
  backend:
    image: himanshukr30/sleepsense-backend:latest
    container_name: sleepsense-backend
    ports:
      - "8000:8000"
    env_file:
      - .env
    environment:
      DB_HOST: host.docker.internal

  frontend:
    image: himanshukr30/sleepsense-frontend:latest
    container_name: sleepsense-frontend
    ports:
      - "8501:8501"
    environment:
      API_URL: http://backend:8000
    depends_on:
      - backend
```

</details>

<details>
<summary><b>Step 4 – Download Docker Images</b></summary>

```bash
docker compose pull
```

</details>

<details>
<summary><b>Step 5 – Start the Application</b></summary>

```bash
docker compose up -d
```

Docker Compose downloads the published images (if needed), creates separate containers for the frontend and backend, and connects them through its automatically created network.

</details>

### Access the Application

| Service | URL |
|---|---|
| Streamlit Frontend | [http://localhost:8501](http://localhost:8501) |
| FastAPI Backend | [http://localhost:8000](http://localhost:8000) |
| Scalar API Documentation | [http://localhost:8000/scalar](http://localhost:8000/scalar) |

### Stop the Application

```bash
docker compose down
```

**Note:** MySQL is not included in the published Docker images. A separately running and accessible MySQL database is required. Database credentials must be configured locally and should never be committed to GitHub.

## Project Structure

```text
sleep-stage-prediction-project/
│
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── db_models.py
│   ├── feature_engineering.py
│   ├── main.py
│   └── model.py
│
├── models/
│   ├── catboost_sleep_stage.cbm
│   └── catboost_feature_columns.pkl
│
├── notebook/
│   └── sleep_stage_model.ipynb
│
├── streamlit_app/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── Home.py
│   ├── api.py
│   └── components/
│
├── .dockerignore
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── LICENSE
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/kumarhimanshukr30/sleep-stage-prediction-project.git

cd sleep-stage-prediction-project
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment:

**Windows:**

```powershell
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

```env
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=sleep_stage_db
```

Create the corresponding MySQL database before starting the API.

### 5. Start the API

```bash
fastapi dev app/main.py
```

## API Documentation

Once the server is running, access the interactive Scalar documentation:

**[Open Scalar API Documentation](http://127.0.0.1:8000/scalar)**

### Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API home |
| POST | `/predict` | Predict sleep stages |
| GET | `/scalar` | Interactive API documentation |

### Prediction Input

The `/predict` endpoint accepts heart rate and motion measurements in JSON format.

<details>
<summary><b>View Example Prediction JSON</b></summary>

```json
{
  "heart": [
    {
      "seconds": 30,
      "heart_rate_bpm": 82
    }
  ],
  "motion": [
    {
      "seconds": 30,
      "acceleration_x_g": 0.02,
      "acceleration_y_g": 0.01,
      "acceleration_z_g": 0.98
    }
  ]
}
```

</details>

The API processes the input, generates the required features, and returns the predicted sleep stages.

## Model Deployment

The trained CatBoost model is saved in `.cbm` format, while the corresponding feature-column order is stored using Joblib.

During API startup, the model and feature columns are loaded for inference.

The prediction pipeline:

1. Receives wearable sensor data.
2. Converts the input into DataFrames.
3. Performs feature engineering.
4. Generates sleep-stage predictions.
5. Stores prediction records in MySQL.
6. Returns predictions as a JSON response.

## Model Limitations

The current model has some limitations that should be considered when interpreting its predictions.

### 1. Limited Input Features

The current application uses four original wearable sensor features:

- Heart rate (BPM).
- Acceleration X (g).
- Acceleration Y (g).
- Acceleration Z (g).

Although additional statistical, rolling-window, lag, and motion-related features are engineered during preprocessing, they are derived from these four original measurements.

The model does not currently use additional physiological measurements such as:

- Heart Rate Variability (HRV).
- Blood Oxygen Saturation (SpO2).
- Respiratory Rate.
- Electrodermal Activity (EDA).

Incorporating additional relevant physiological features may improve the model's ability to distinguish between sleep stages, although improvement would need to be validated experimentally.

### 2. Imbalanced Sleep-Stage Distribution

Sleep-stage labels are naturally imbalanced in the dataset.

Typically, NREM sleep occupies a larger proportion of total sleep duration than REM sleep and wake periods.

As a result, the model has fewer observations for some sleep stages during training, which may affect its ability to identify less frequent classes accurately.

### 3. Generalization Limitations

The dataset contains wearable measurements from 31 participants.

Although participant-wise validation is used to evaluate generalization to unseen individuals, performance on a larger and more diverse population may differ.

### 4. Prediction Accuracy

Sleep-stage classification is a challenging task because different sleep stages can have overlapping heart rate and movement patterns.

The current model relies only on heart rate and wrist acceleration measurements. Additional sensor information and a larger, more balanced dataset may help improve classification performance.

However, adding more features does not automatically guarantee better predictions. Their contribution must be evaluated through appropriate validation.

### 5. Intended Use

This project is developed for educational and research purposes.

Predictions should not be interpreted as clinically validated sleep-stage measurements or used for medical diagnosis.

## Future Improvements

- Improve sleep-stage classification performance.
- Evaluate generalization across more participants.
- Develop continuous sleep monitoring.
- Integrate additional wearable sensor features.
- Develop a mobile application for sleep monitoring.

## Dataset Reference

SleepAccel: *Motion and heart rate from a wrist-worn wearable and labeled sleep from polysomnography*, Version 1.0.0. PhysioNet.

[https://physionet.org/content/sleep-accel/1.0.0/](https://physionet.org/content/sleep-accel/1.0.0/)

This project is intended for research and educational purposes and is not a medical diagnostic system.

---

## Resources and Documentation

| Technology | Official Documentation |
|---|---|
| Python | [Python Docs](https://docs.python.org/3/) |
| Pandas | [Pandas Docs](https://pandas.pydata.org/docs/) |
| NumPy | [NumPy Docs](https://numpy.org/doc/) |
| Scikit-learn | [Scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html) |
| CatBoost | [CatBoost Docs](https://catboost.ai/docs/) |
| FastAPI | [FastAPI Docs](https://fastapi.tiangolo.com/) |
| Streamlit | [Streamlit Docs](https://docs.streamlit.io/) |
| MySQL | [MySQL Docs](https://dev.mysql.com/doc/) |
| SQLModel | [SQLModel Docs](https://sqlmodel.tiangolo.com/) |
| SQLAlchemy | [SQLAlchemy Docs](https://docs.sqlalchemy.org/) |
| Docker | [Docker Docs](https://docs.docker.com/) |
| Docker Compose | [Docker Compose Docs](https://docs.docker.com/compose/) |
| Git | [Git Documentation](https://git-scm.com/doc) |
| GitHub | [GitHub Docs](https://docs.github.com/) |

## Author

**Himanshu Kumar**

- GitHub: [@kumarhimanshukr30](https://github.com/kumarhimanshukr30)
- Project Repository: [Sleep Stage Prediction API](https://github.com/kumarhimanshukr30/sleep-stage-prediction-project)

---

<p align="center">
  ⭐ If you find this project interesting, consider giving it a star on GitHub!
</p>
