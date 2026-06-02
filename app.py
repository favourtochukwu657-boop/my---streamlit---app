import streamlit as st

st.title("💱 Currency Converter")

naira = st.number_input(
    "Enter Amount in Naira (NGN)",
    min_value=0.0,
    step=100.0
)

currency = st.selectbox(
    "Convert To",
    ["USD", "EUR", "GBP", "INR", "UGX"]
)

rates = {
    "USD": 0.00063,
    "EUR": 0.00058,
    "GBP": 0.00054,
    "INR": 0.046,
    "UGX": 2.75
}

if st.button("Convert"):
    result = naira * rates[currency]
    st.success(f"₦{naira:,.2f} = {result:.2f} {currency}")