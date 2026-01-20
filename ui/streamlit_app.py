import streamlit as st
import requests

# -------------------------------
# App title
# -------------------------------
st.title("🏠 House Price Prediction")
st.write("Enter house details to predict the price")

# -------------------------------
# Input fields
# -------------------------------
med_inc = st.number_input(
    "Median Income",
    min_value=0.0,
    value=5.0,
    step=0.1
)

ave_rooms = st.number_input(
    "Average Rooms",
    min_value=0.0,
    value=5.0,
    step=0.1
)

ave_occup = st.number_input(
    "Average Occupancy",
    min_value=0.0,
    value=3.0,
    step=0.1
)

# -------------------------------
# Predict button
# -------------------------------
if st.button("Predict House Price"):
    # Prepare JSON payload
    payload = {
        "MedInc": med_inc,
        "AveRooms": ave_rooms,
        "AveOccup": ave_occup
    }

    try:
        # Call FastAPI backend
        response = requests.post(
            "http://api:8002/predict",
            json=payload,
            timeout=5
        )

        if response.status_code == 200:
            result = response.json()
            st.success(f"🏷️ Predicted House Price: {result['predicted_house_price']:.2f}")
        else:
            st.error(f"API Error: {response.text}")

    except requests.exceptions.RequestException as e:
        st.error(f"Could not connect to API: {e}")
