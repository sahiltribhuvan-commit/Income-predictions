import streamlit as st
import pandas as pd
import joblib
import numpy as np

# 1. Load the "brain" (the model)
model = joblib.load('income_predictor_model.pkl')

st.title("💰 Income Prediction Tool")
st.write("Enter details below to predict estimated annual income.")

# 2. Create the UI Inputs
age = st.slider("Select Age", 18, 80, 30)
work_exp = st.slider("Years of Work Experience", 0, 50, 5)
education = st.selectbox("Education Level", ["High School", "Bachelor's", "Master's"])
location = st.selectbox("Location", ["Urban", "Suburban", "Rural"])

# 3. Handle Prediction Logic
if st.button("Predict Income"):
    # Note: You would need to encode the text inputs back to numbers here
    # This is a simplified example
    input_data = np.array([[age, 1, 1, 0, 1, work_exp, 1, 1, 4, 1, 1, 0, 2]])
    prediction = model.predict(input_data)
    
    st.success(f"The predicted income is: ${prediction[0]:,.2f}")