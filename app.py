# Import required libraries
import streamlit as st
import pandas as pd
import joblib

# Configure the Streamlit page
st.set_page_config(
    page_title="Dime Logistics - Delivery Risk Predictor",
    page_icon="🚚",
    layout="wide"
)

# Load the trained Logistic Regression pipeline
model = joblib.load("scripts/outputs/logistic_regression_pipeline.pkl")

# Application heading
st.title("🚚 Dime Logistics - Delivery Risk Predictor")

st.write(
    "Predict the likelihood of a shipment being delivered late "
    "using the Logistic Regression model."
)

st.info(
    "This is a proof-of-concept tool. Predictions are estimates "
    "and should support, not replace, operational judgement."
)

# Shipment information form
st.subheader("Enter Shipment Details")

with st.form("shipment_form"):

    col1, col2 = st.columns(2)

    with col1:
        lane_id = st.text_input("Lane ID", "LANE_01")
        origin_hub = st.text_input("Origin Hub ID", "HUB_01")
        destination_hub = st.text_input("Destination Hub ID", "HUB_02")
        service_level = st.selectbox(
            "Service Level",
            ["Standard", "Express", "Priority"]
        )
        carrier_id = st.text_input("Carrier ID", "CR01")
        weight = st.number_input("Weight (kg)", min_value=0.1, value=5.0)

    with col2:
        parcel_count = st.number_input(
            "Parcel Count", min_value=1, value=1
        )
        transit_days = st.number_input(
            "Promised Transit Days", min_value=1, value=2
        )
        pickup_hour = st.slider("Pickup Hour", 0, 23, 9)
        departure_hour = st.slider("Departure Hour", 0, 23, 10)
        departure_day = st.selectbox(
            "Departure Day",
            list(range(7)),
            format_func=lambda x: [
                "Monday", "Tuesday", "Wednesday",
                "Thursday", "Friday", "Saturday", "Sunday"
            ][x]
        )

    submitted = st.form_submit_button("Predict Delivery Risk")

# Generate prediction
if submitted:

    shipment = pd.DataFrame([{
        "Lane_ID": lane_id,
        "Origin_Hub_ID": origin_hub,
        "Destination_Hub_ID": destination_hub,
        "Service_Level": service_level,
        "Carrier_ID": carrier_id,
        "Weight_kg": weight,
        "Parcel_Count": parcel_count,
        "Promised_Transit_Days": transit_days,
        "Pickup_Hour": pickup_hour,
        "Departure_Hour": departure_hour,
        "Departure_DayOfWeek": departure_day
    }])

    probability = model.predict_proba(shipment)[0][1]
    prediction = model.predict(shipment)[0]

    st.subheader("Prediction Results")

    st.metric("Estimated Late Delivery Probability", f"{probability:.1%}")

    if prediction == 1:
        st.error("Potential Late Delivery — Review Recommended")
    else:
        st.success("Predicted On-Time Delivery")

    st.progress(float(probability))

    st.caption(
        "This prediction uses a newly reconstructed chronological "
        "80/20 training split and pickup time as a proxy for departure time."
    )