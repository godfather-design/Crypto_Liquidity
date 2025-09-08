import streamlit as st
import joblib
import pandas as pd

# Load trained model + feature list
model_data = joblib.load("models/best_model.pkl")
model = model_data["model"]
feature_names = model_data["features"]

st.title("🚀 Crypto Liquidity Prediction App")

st.write("Enter feature values below:")

# Collect user input
user_input = {}

for feature in feature_names:
    user_input[feature] = st.number_input(f"Enter {feature}:", value=0.0, key=feature)

# Convert to DataFrame
input_df = pd.DataFrame([user_input])

# Predict
if st.button("Predict Liquidity"):
    prediction = model.predict(input_df)[0]
    st.success(f"💰 Predicted Liquidity: {prediction:.4f}")
