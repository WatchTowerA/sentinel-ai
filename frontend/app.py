import sys
import os
import streamlit as st

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from backend.market_data import get_company_data
from backend.analysis import analyze_company
from backend.report import generate_report
from backend.ai_report import generate_ai_report


st.set_page_config(
    page_title="Sentinel AI",
    page_icon="🛰",
    layout="wide"
)


def format_number(value):
    if value == "Unavailable" or value is None:
        return "Unavailable"

    if value >= 1_000_000_000_000:
        return f"${value / 1_000_000_000_000:.2f}T"

    if value >= 1_000_000_000:
        return f"${value / 1_000_000_000:.2f}B"

    if value >= 1_000_000:
        return f"${value / 1_000_000:.2f}M"

    return str(value)


st.title("🛰 Sentinel AI")
st.subheader("Market Intelligence System")

st.write(
    "Sentinel analyzes company fundamentals, momentum, valuation, and risk "
    "to generate a structured AI-assisted market report."
)


ticker = st.text_input("Enter stock ticker", value="MSFT").upper()

use_ai = st.checkbox("Generate Mistral AI analysis", value=False)

analyze_button = st.button("Analyze Stock")


if analyze_button:
    try:
        with st.spinner("Sentinel is gathering market data..."):
            data = get_company_data(ticker)

        with st.spinner("Sentinel is calculating scores..."):
            analysis = analyze_company(data)
            report = generate_report(data, analysis)

        st.divider()

        st.header(f"{data['name']} ({ticker})")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Current Price", f"${data['price']}")

        with col2:
            st.metric("P/E Ratio", data["pe_ratio"])

        with col3:
            st.metric("Market Cap", format_number(data["market_cap"]))

        st.divider()

        st.header("🛰 Sentinel Rating")

        st.metric("Final Sentinel Score", f"{analysis['overall']}/100")
        st.progress(int(analysis["overall"]) / 100)

        col1, col2, col3, col4, col5 = st.columns(5)

        with col1:
            st.metric("🏰 Fortress", f"{analysis['fortress']}/100")

        with col2:
            st.metric("🚀 Growth", f"{analysis['growth']}/100")

        with col3:
            st.metric("⚔ Momentum", f"{analysis['momentum']}/100")

        with col4:
            st.metric("💰 Valuation", f"{analysis['valuation']}/100")

        with col5:
            st.metric("⚠ Risk", f"{analysis['risk']}/100")

        st.divider()

        st.header("⚔ Momentum Data")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("6-Month Return", f"{data['six_month_return']}%")

        with col2:
            st.metric("1-Year Return", f"{data['one_year_return']}%")

        with col3:
            st.metric("Above 200-Day Avg", str(data["above_200_day"]))

        st.divider()

        st.header("📈 Price History")

        history = data.get("history")

        if history is not None and not history.empty:
            st.line_chart(history["Close"])
        else:
            st.warning("No price history available.")

        st.divider()

        st.header("📊 Financial Data")

        st.write(f"**Profit Margin:** {data['profit_margin']}")
        st.write(f"**Revenue Growth:** {data['revenue_growth']}")

        st.divider()

        st.header("🧠 Sentinel Rule-Based Report")
        st.text(report)

        if use_ai:
            st.divider()
            st.header("🤖 Mistral AI Analysis")

            with st.spinner("Mistral is generating Sentinel's AI report..."):
                ai_report = generate_ai_report(data, analysis)

            st.write(ai_report)

    except Exception as e:
        st.error("Sentinel encountered an error.")
        st.write(e)