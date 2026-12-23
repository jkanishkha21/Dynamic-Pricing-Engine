import streamlit as st
import pandas as pd
import joblib

# Load trained model and feature names
model = joblib.load("dynamic_pricing_model (3).pkl")
model_features = joblib.load("model_features.pkl")

st.title("Dynamic Pricing Engine")
st.write("ML-based Product Demand Prediction and Pricing Analysis")

st.subheader("Enter Product Details")

category = st.selectbox(
    "Product Category",
    ["Furniture", "Office Supplies", "Technology"]
)

sub_category = st.selectbox(
    "Sub-Category",
    [
        "Bookcases", "Chairs", "Labels", "Tables",
        "Storage", "Furnishings", "Art", "Phones",
        "Binders", "Appliances", "Paper", "Accessories",
        "Copiers", "Envelopes", "Fasteners",
        "Supplies", "Machines"
    ]
)

region = st.selectbox(
    "Region",
    ["Central", "East", "South", "West"]
)

segment = st.selectbox(
    "Customer Segment",
    ["Consumer", "Corporate", "Home Office"]
)

unit_price = st.number_input(
    "Unit Price",
    min_value=0.01,
    value=100.0
)

discount = st.slider(
    "Discount",
    min_value=0.0,
    max_value=0.8,
    value=0.1
)

if st.button("Predict Demand"):

    input_data = pd.DataFrame([{
        "Category": category,
        "Sub_Category": sub_category,
        "Region": region,
        "Segment": segment,
        "Discount": discount,
        "Unit_Price": unit_price
    }])

    input_data = pd.get_dummies(
        input_data,
        columns=[
            "Category",
            "Sub_Category",
            "Region",
            "Segment"
        ],
        drop_first=True
    )

    input_data = input_data.reindex(
        columns=model_features,
        fill_value=0
    )

    prediction = model.predict(input_data)[0]

    st.subheader("Prediction Result")
    st.metric("Predicted Product Demand", round(prediction, 2))
    st.metric(
        "Estimated Sales",
        f"${unit_price * prediction:.2f}"
    )
