
import streamlit as st
import requests
import os

# API Configuration
API_BASE_URL = os.getenv(
    "API_BASE_URL",
    "http://localhost:8000"
)

# Page Configuration
st.set_page_config(
    page_title="Iris Classifier",
    page_icon="🌸",
    layout="centered"
)

# Application Title
st.title("🌸 Iris Flower Classifier")
st.write("Enter flower measurements to predict its species.")

st.subheader("Enter Flower Measurements")

sepal_length = st.number_input(
    "Sepal Length (cm)",
    min_value=0.0,
    max_value=10.0,
    value=5.1,
    step=0.1
)

sepal_width = st.number_input(
    "Sepal Width (cm)",
    min_value=0.0,
    max_value=10.0,
    value=3.5,
    step=0.1
)

petal_length = st.number_input(
    "Petal Length (cm)",
    min_value=0.0,
    max_value=10.0,
    value=1.4,
    step=0.1
)

petal_width = st.number_input(
    "Petal Width (cm)",
    min_value=0.0,
    max_value=10.0,
    value=0.2,
    step=0.1
)




if st.button("Predict Species"):

    feature_array = [
        sepal_length,
        sepal_width,
        petal_length,
        petal_width
    ]

    try:
        response = requests.post(
            f"{API_BASE_URL}/predict",
            json={"feature_array": feature_array},
            timeout=10
        )

        response.raise_for_status()

        result = response.json()

        # Debugging
        st.write("Input Features:", feature_array)
        st.write("API URL:", API_BASE_URL)
        st.write("Status Code:", response.status_code)
        st.json(result)

        species = result["prediction"]["class_name"]

        st.success(f"Predicted Species: {species}")

    except requests.exceptions.ConnectionError:
        st.error("Cannot connect to the prediction API.")

    except requests.exceptions.Timeout:
        st.error("The API request timed out.")

    except requests.exceptions.HTTPError as e:
        st.error(f"API Error: {e}")

    except (KeyError, ValueError):
        st.error("Invalid response received from the API.")
