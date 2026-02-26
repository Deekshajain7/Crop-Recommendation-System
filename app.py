import streamlit as st
import numpy as np
import pickle
import os


# Load Saved Model Files


model = pickle.load(open("crop_model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))
le = pickle.load(open("label_encoder.pkl", "rb"))


# Streamlit UI


st.set_page_config(page_title="Crop Recommendation System", page_icon="🌾")

st.title("🌾 Crop Recommendation System")
st.write("Enter soil and weather details to get the best crop recommendation.")


# User Inputs


N = st.number_input("Nitrogen (N)", min_value=0.0)
P = st.number_input("Phosphorus (P)", min_value=0.0)
K = st.number_input("Potassium (K)", min_value=0.0)
temperature = st.number_input("Temperature (°C)", min_value=0.0)
humidity = st.number_input("Humidity (%)", min_value=0.0)
ph = st.number_input("pH Value", min_value=0.0)
rainfall = st.number_input("Rainfall (mm)", min_value=0.0)


# Prediction Button


if st.button("🌱 Recommend Crop"):

    try:
        # Prepare input data
        input_data = np.array([[N, P, K, temperature, humidity, ph, rainfall]])

        # Scale input
        input_scaled = scaler.transform(input_data)

        # Predict
        prediction = model.predict(input_scaled)

        # Convert label back to crop name
        crop = le.inverse_transform(prediction)

        st.success(f"✅ Recommended Crop: {crop[0]}")

    except Exception as e:
        st.error("⚠️ Something went wrong. Please check model files.")
        st.write(e)