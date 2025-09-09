import streamlit as st
import joblib
import pandas as pd
from config.config import MODEL_PATH, APP_TITLE, APP_DESCRIPTION   


def main():
    # Load trained model + feature list
    model_data = joblib.load(MODEL_PATH)
    model = model_data["model"]
    feature_names = model_data["features"]

    # Use config values
    st.title(APP_TITLE)
    st.write(APP_DESCRIPTION)

    # Collect user input
    user_input = {}
    for feature in feature_names:
        user_input[feature] = st.number_input(
            f"Enter {feature}:",
            value=0.0,
            key=feature
        )

    # Convert to DataFrame
    input_df = pd.DataFrame([user_input])

    # Predict
    if st.button("Predict Liquidity"):
        prediction = model.predict(input_df)[0]
        st.success(f"Predicted Liquidity: {prediction:.4f}")
