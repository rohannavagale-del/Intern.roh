import streamlit as st
import pandas as pd

st.title("Crypto Trader Sentiment Analysis")

data = pd.read_csv("historical_data.csv")

st.subheader("Dataset Preview")
st.write(data.head())