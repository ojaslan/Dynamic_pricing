import streamlit as st
import pandas as pd
import joblib
import numpy as np

# Load model
model = joblib.load("../model/model.pkl")
encoders = joblib.load("../model/encoders.pkl")

st.set_page_config(page_title="AI Pricing System", layout="wide")

st.title("💰 AI Smart Dynamic Pricing System")

# Sidebar inputs
st.sidebar.header("Input Features")

demand = st.sidebar.slider("Demand", 10, 500, 200)
inventory = st.sidebar.slider("Inventory", 0, 300, 100)
base_price = st.sidebar.slider("Base Price", 5.0, 100.0, 50.0)
competitor_price = st.sidebar.slider("Competitor Price", 5.0, 120.0, 60.0)

time_of_day = st.sidebar.selectbox("Time of Day", ["morning", "afternoon", "evening", "night"])
day_of_week = st.sidebar.selectbox("Day Type", ["weekday", "weekend"])
weather = st.sidebar.selectbox("Weather", ["clear", "rain", "storm"])
traffic = st.sidebar.selectbox("Traffic", ["low", "medium", "high"])

holiday = st.sidebar.selectbox("Holiday", [0, 1])
rating = st.sidebar.slider("Customer Rating", 1.0, 5.0, 4.0)

# Create input df
input_df = pd.DataFrame({
    "demand": [demand],
    "inventory": [inventory],
    "base_price": [base_price],
    "competitor_price": [competitor_price],
    "time_of_day": [time_of_day],
    "day_of_week": [day_of_week],
    "weather": [weather],
    "is_holiday": [holiday],
    "customer_rating": [rating],  
    "traffic_level": [traffic]
})

# Encode
for col in encoders:
    input_df[col] = encoders[col].transform(input_df[col])

# Feature engineering
input_df["demand_supply_ratio"] = input_df["demand"] / (input_df["inventory"] + 1)
input_df["price_gap"] = input_df["base_price"] - input_df["competitor_price"]
input_df["high_demand_flag"] = (input_df["demand"] > 300).astype(int)
input_df["is_raining"] = input_df["weather"].apply(lambda x: 1 if x in [1, 2] else 0)
input_df["market_noise"] = np.random.normal(0, 1, 1)

# Predict
if st.button("Predict Price"):
    prediction = model.predict(input_df)[0]

    st.success(f"💵 Recommended Price: ₹ {round(prediction, 2)}")

    if prediction > base_price:
        st.info("📈 Price increased due to high demand / conditions")
    else:
        st.warning("📉 Competitive pricing applied")