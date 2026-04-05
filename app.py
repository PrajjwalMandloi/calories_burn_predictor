
import streamlit as st
import numpy as np
import pickle

# Load model
model = pickle.load(open("calorie_model.pkl", "rb"))

st.title("🔥 Calorie Burn Prediction")

age = st.slider("Age", 10, 80)
gender = st.selectbox("Gender", ["Male", "Female"])
height = st.number_input("Height (cm)")
weight = st.number_input("Weight (kg)")
duration = st.slider("Duration (min)", 1, 120)
heart_rate = st.slider("Heart Rate", 60, 180)
body_temp = st.slider("Body Temp", 36, 42)

gender = 0 if gender == "Male" else 1

if st.button("Predict"):
    data = np.array([[age, gender, height, weight, duration, heart_rate, body_temp]])
    prediction = model.predict(data)

    st.success(f"🔥 Calories Burned: {prediction[0]:.2f}")
