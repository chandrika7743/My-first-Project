import streamlit as st

st.set_page_config(page_title="Market analysis", layout="wide")

st.sidebar.title("Navigation")
app = st.sidebar.radio("Go to", ["Market Basket","CLV Dashboard", "Customer Lifetime Value", "Sentiment Analysis"])

if app == "Market Basket":
    import marketbasket
    marketbasket.run_marketbasket()
elif app== "CLV Dashboard":
    import clv
    clv.run_clv_dashboard() 

elif app == "Customer Lifetime Value":
    import customer
    customer.run_clv()

elif app == "Sentiment Analysis":
    import sentiment
    sentiment.run_sentiment()
