# import library
import yfinance as yf
import streamlit as st


# function get API Yahoo Finance
@st.cache_data(ttl=3600)
def getData(ticker, start, end):

    # set the ticker and datetime
    dataset = yf.Ticker(ticker).history(start=start, end=end).reset_index()

    # set the features
    dataset = dataset[["Date", "Open", "High", "Low", "Close"]]

    # sort data by Date
    # dataset = dataset.sort_values(by="Date", ascending=False)

    # return values
    return dataset
