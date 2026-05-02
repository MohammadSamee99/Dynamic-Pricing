import streamlit as st
from src.predict import predict_price

st.title("📊 Dynamic Pricing Engine")

category = st.selectbox("Category", ["Electronics", "Home", "Clothing", "Sports", "Beauty"])
current_price = st.number_input("Current Price")
demand = st.number_input("Demand")
inventory = st.number_input("Inventory")
competitor_price = st.number_input("Competitor Price")
season = st.selectbox("Season", ["Winter", "Summer", "Monsoon"])
hour = st.slider("Hour", 0, 23)
customer_segment = st.selectbox("Customer Segment", ["Budget", "Premium"])

if st.button("Predict Price"):

    input_data = {
        "product_id": 1,
        "category": category,
        "current_price": current_price,
        "demand": demand,
        "inventory": inventory,
        "competitor_price": competitor_price,
        "season": season,
        "hour": hour,
        "customer_segment": customer_segment
    }

    price = predict_price(input_data)

    st.success(f"💰 Optimal Price: {price}")