# library dashboard
import streamlit as st

# import other library
from datetime import datetime, timedelta

# import custom function
import class_dataset as dt
import class_visualization as vs

# config streamlit
st.set_page_config(
    page_title="My Dashboard Stock Prices",
    layout="wide",
    initial_sidebar_state="auto",
)

# container-header
st.markdown("## Analytics Dashboard of Stock Price and Cryptocurrency")

# split two columns
col_sidebar, col_content = st.columns(spec=[0.3, 0.7], gap="medium")

# section-sidebar
with col_sidebar:
    st.info("Config Dataset")
    with st.form("form"):
        ticker = st.selectbox(
            label="Choose a Dataset",
            options=["BTC-USD", "ETH-USD", "INTC", "AMD", "AAPL", "NVDA"],
        )
        start_date = st.date_input(
            label="Start Date",
            value=datetime.now() - timedelta(days=365),
        )
        end_date = st.date_input(
            label="End Date",
            value=datetime.now(),
        )
        submit = st.form_submit_button(
            label="Submit Process",
            type="primary",
        )

# call function getData for load dataset
current_data = dt.getData(ticker, start_date, end_date)

# section-content
with col_content:
    st.info(f"Historical Data {ticker}")
    st.dataframe(
        data=current_data,
        column_config={
            "Date": st.column_config.DateColumn(format="YYYY-MM-DD"),
            "Open": st.column_config.NumberColumn(format="$%,.2f"),
            "High": st.column_config.NumberColumn(format="$%,.2f"),
            "Low": st.column_config.NumberColumn(format="$%,.2f"),
            "Close": st.column_config.NumberColumn(format="$%,.2f"),
        },
    )


st.subheader("Market Overview & Historical Details")
st.caption("Data loaded via cached environment")

# List of market assets to display
market_tickers = [
    {"name": "Bitcoin", "symbol": "BTC-USD"},
    {"name": "Ethereum", "symbol": "ETH-USD"},
    {"name": "Intel", "symbol": "INTC"},
    {"name": "AMD", "symbol": "AMD"},
    {"name": "Apple", "symbol": "AAPL"},
    {"name": "NVIDIA", "symbol": "NVDA"},
]

# split two columns, side-by-side layout configuration
col1, col2 = st.columns(spec=[0.5, 0.5], gap="medium")

# Dynamically fetch data and render charts
for index, item in enumerate(market_tickers):

    # Alternate columns based on even or odd index for grid alignment
    target_col = col1 if index % 2 == 0 else col2

    # Process dataset and generate plot
    loop_data = dt.getData(item["symbol"], start_date, end_date)
    loop_fig = vs.timeseries(loop_data, item["name"])

    # Display chart in the designated column
    target_col.plotly_chart(loop_fig)
