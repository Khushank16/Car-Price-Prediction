
import streamlit as st
import pickle
import pandas as pd

# Load trained model
with open("best_model.pkl", "rb") as file:
    model = pickle.load(file)

# Load encoders
with open("encoders.pkl", "rb") as file:
    encoders = pickle.load(file)

# Page configuration
st.set_page_config(
    page_title="Car Price Prediction",
    page_icon="🚗",
    layout="wide"
)

st.title("🚗 Car Price Prediction")
st.write("Predict the selling price of your car using Machine Learning.")

st.divider()

# Input section
st.subheader("Enter Car Details")

col1, col2 = st.columns(2)

with col1:
    car_name = st.selectbox(
        "Car Name",
        options=sorted(encoders["Car_Name"].classes_)
    )

    year = st.number_input(
        "Manufacturing Year",
        min_value=1990,
        max_value=2026,
        value=2018,
        step=1
    )

    present_price = st.number_input(
        "Present Price (Lakhs)",
        min_value=0.0,
        value=8.0,
        step=0.1
    )

    kms_driven = st.number_input(
        "Kilometers Driven",
        min_value=0,
        value=30000,
        step=1000
    )

with col2:
    fuel_type = st.selectbox(
        "Fuel Type",
        options=sorted(encoders["Fuel_Type"].classes_)
    )

    seller_type = st.selectbox(
        "Seller Type",
        options=sorted(encoders["Seller_Type"].classes_)
    )

    transmission = st.selectbox(
        "Transmission",
        options=sorted(encoders["Transmission"].classes_)
    )

st.divider()

# Prediction
if st.button("Predict Selling Price", use_container_width=True):

    # Encode categorical inputs
    car_encoded = encoders["Car_Name"].transform([car_name])[0]
    fuel_encoded = encoders["Fuel_Type"].transform([fuel_type])[0]
    seller_encoded = encoders["Seller_Type"].transform([seller_type])[0]
    transmission_encoded = encoders["Transmission"].transform([transmission])[0]

    # Prepare input data in training column order
    input_data = pd.DataFrame([{
        "Car_Name": car_encoded,
        "Year": year,
        "Present_Price": present_price,
        "Kms_Driven": kms_driven,
        "Fuel_Type": fuel_encoded,
        "Seller_Type": seller_encoded,
        "Transmission": transmission_encoded
    }])

    # Predict
    prediction = model.predict(input_data)[0]

    st.success("Prediction Completed!")

    st.subheader("Predicted Selling Price")
    st.metric(
        label="Estimated Car Selling Price",
        value=f"₹ {prediction:.2f} Lakhs"
    )

    st.caption("This is an estimated price based on your trained Decision Tree Regressor model.")
