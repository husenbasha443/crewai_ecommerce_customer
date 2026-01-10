import streamlit as st
from src.ecommerce_support_crewai.main import run_crew

st.set_page_config(page_title="E-commerce Support AI", layout="centered")

st.title("🛒 E-commerce Customer Support (CrewAI)")

order_id = st.text_input("Enter your Order ID")

if st.button("Submit"):
    if not order_id:
        st.warning("Please enter an Order ID")
    else:
        with st.spinner("Processing your request..."):
            response = run_crew(order_id)

        st.success("Support Response")
        st.write(response)
