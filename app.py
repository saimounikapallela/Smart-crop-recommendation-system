
import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("random_forest_crop_model.pkl")

# Page configuration
st.set_page_config(
    page_title="SmartCrop",
    page_icon="🌱",
    layout="wide"
)

# Heading
st.title("🌱 SmartCrop - Crop Recommendation System")
st.write("Enter soil and weather details to get a suitable crop recommendation.")

st.divider()

# Input sections

st.subheader("Soil Nutrients")

col1, col2, col3 = st.columns(3)

with col1:
    st.caption("Recommended input range: 0–140")
    N = st.text_input("Nitrogen (N)", value="90")

with col2:
    st.caption("Recommended input range: 5–145")
    P = st.text_input("Phosphorus (P)", value="42")

with col3:
    st.caption("Recommended input range: 5–205")
    K = st.text_input("Potassium (K)", value="43")


st.subheader("Weather and Soil Conditions")

col4, col5, col6, col7 = st.columns(4)

with col4:
    st.caption("Input range: 8–44 °C")
    temperature = st.text_input("Temperature (°C)", value="20.5")

with col5:
    st.caption("Input range: 14–100%")
    humidity = st.text_input("Humidity (%)", value="80")

with col6:
    st.caption("Input range: 3.5–10 pH")
    ph = st.text_input("Soil pH", value="6.5")

with col7:
    st.caption("Input range: 20–300 mm")
    rainfall = st.text_input("Rainfall (mm)", value="200")


# Prediction
if st.button("🌱 Recommend Crop", type="primary"):

    input_data = pd.DataFrame(
        [[N, P, K, temperature, humidity, ph, rainfall]],
        columns=[
            "N", "P", "K", "temperature",
            "humidity", "ph", "rainfall"
        ]
    )

    prediction = model.predict(input_data)

    st.success(f"Recommended Crop: {prediction[0]}")
