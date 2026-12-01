# Iris Flower Classification – Full-Stack Application

A full-stack Machine Learning application that predicts Iris flower species using a trained Logistic Regression model.

The project integrates a Streamlit frontend, FastAPI backend, and PostgreSQL database, with Docker Compose for containerization and orchestration.

## Features

- Predict Iris flower species using four input measurements.
- REST API built with FastAPI.
- Interactive user interface built with Streamlit.
- Input validation using Pydantic.
- Store prediction records in PostgreSQL.
- Dockerized services managed with Docker Compose.
- Persistent PostgreSQL storage using Docker volumes.

## Tech Stack

- **Python**
- **Scikit-learn** – Machine Learning model
- **FastAPI** – Backend REST API
- **Streamlit** – Frontend interface
- **PostgreSQL 16** – Database
- **Docker & Docker Compose** – Containerization and orchestration

## Project Structure

```text
iris-fullstack-classifier/
├── api/
│   ├── model/
│   │   └── iris_model.pkl
│   ├── main.py
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── .dockerignore
│   └── .env.example
├── ui/
│   ├── app.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .dockerignore
├── compose.yaml
├── .gitignore
└── README.md
```

## Prerequisites

- Docker Desktop
- Docker Compose

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/iris-fullstack-classifier.git
cd iris-fullstack-classifier
```

### 2. Configure environment variables

Create `api/.env` based on `api/.env.example`.

```env
DATABASE_URL=postgresql://iris_user:iris_password@db:5432/iris_db
```

### 3. Build and run the application

```bash
docker compose up --build
```

### 4. Access the application

- **Streamlit UI:** http://localhost:8501
- **FastAPI:** http://localhost:8000
- **API Documentation:** http://localhost:8000/docs

## Database

PostgreSQL stores prediction records in the `inferences` table, including:

- Input features
- Predicted class
- Prediction timestamp

A named Docker volume is used to persist database data across container restarts.

## Machine Learning Model

The application uses a trained Logistic Regression classifier based on the Iris dataset.

The model predicts one of three species:

- Setosa
- Versicolor
- Virginica

## Stopping the Application

```bash
docker compose down
```

Database data is preserved because the named volume is not removed.

To remove containers and database volume intentionally:

```bash
docker compose down -v
```

**Warning:** The `-v` option permanently removes the database volume and its stored data.