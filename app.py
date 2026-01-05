import streamlit as st
import numpy as np
import joblib

# Load model
model = joblib.load("knn_model.pkl")  # filename same irukkattum

st.title("👥 Social Network Ads Prediction")

age = st.number_input("Age", min_value=18, max_value=70, value=30)
salary = st.number_input("Estimated Salary", min_value=10000, max_value=200000, value=50000)

if st.button("Predict 🚀"):
    input_data = np.array([[age, salary]])
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("✅ User WILL BUY")
    else:
        st.error("❌ User WILL NOT BUY")
