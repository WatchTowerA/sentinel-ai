import sys
import os
import streamlit as st
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from backend.market_data import get_company_data
from backend.analysis import analyze_company
from backend.report import generate_report
from backend.ai_report import generate_ai_report
from backend.scanner import scan_tickers
from backend.explainability import generate_score_reasons
from backend.portfolio import analyze_portfolio
from backend.storage import save_stock_analysis, get_analysis_history


st.set_page_config(
    page_title="Sentinel AI",
    page_icon="🛰",
    layout="wide"
)


def format_number(value):
    if value == "Unavailable" or value is None:
        return "Unavailable"

    if isinstance(value, str):
        return value

    if value >= 1_000_000_000_000:
        return f"${value / 1_000_000_000_000:.2f}T"

    if value >= 1_000_000_000:
        return f"${value / 1_000_000_000:.2f}B"

    if value >= 1_000_000:
        return f"${value / 1_000_000:.2f}M"

    return str(value)


@st.cache_data
def convert_df_to_csv(df):
    return df.to_csv(index=False).encode("utf-8")


st.title("🛰 Sentinel AI")
st.subheader("Market Intelligence System")

st.write(
    "Sentinel analyzes company fundamentals, momentum, valuation, risk, "
    "watchlists, portfolios, and saved analysis history."
)


tab1, tab2, tab3, tab4 = st.tabs([
    "Single Stock Analysis",
    "Watchlist Scanner",
    "Portfolio Guardian",
    "Analysis History"
])


# ==========================================================
# TAB 1: SINGLE STOCK ANALYSIS
# ==========================================================

with tab1:
    ticker = st.text_input("Enter stock ticker", value="MSFT").upper()

    use_ai = st.checkbox("Generate Mistral AI analysis", value=False)

    analyze_button = st.button("Analyze Stock", key="single_stock_button")

    if analyze_button:
        try:
            with st.spinner("Sentinel is gathering market data..."):
                data = get_company_data(ticker)

            with st.spinner("Sentinel is calculating scores..."):
                analysis = analyze_company(data)
                report = generate_report(data, analysis)
                reasons = generate_score_reasons(data, analysis)

            save_stock_analysis(ticker, data, analysis)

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

            st.header("🔎 Score Explanation")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.subheader("Strengths")
                for item in reasons["strengths"]:
                    st.write(f"✓ {item}")

            with col2:
                st.subheader("Weaknesses")
                for item in reasons["weaknesses"]:
                    st.write(f"– {item}")

            with col3:
                st.subheader("Risk Flags")
                for item in reasons["risks"]:
                    st.write(f"⚠ {item}")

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

            st.header("🧠 Sentinel Rule-Based Report")
            st.text(report)

            st.success("Analysis saved to Sentinel memory.")

            if use_ai:
                st.divider()
                st.header("🤖 Mistral AI Analysis")

                with st.spinner("Mistral is generating Sentinel's AI report..."):
                    ai_report = generate_ai_report(data, analysis)

                st.write(ai_report)

        except Exception as e:
            st.error("Sentinel encountered an error.")
            st.write(e)


# ==========================================================
# TAB 2: WATCHLIST SCANNER
# ==========================================================

with tab2:
    st.header("📡 Watchlist Scanner")

    st.write(
        "Enter multiple stock tickers. Sentinel will analyze and rank them "
        "by final score."
    )

    ticker_input = st.text_area(
        "Tickers",
        value="MSFT\nAAPL\nNVDA\nGME\nBABA",
        height=180
    )

    scan_button = st.button("Scan Watchlist", key="watchlist_button")

    if scan_button:
        tickers = ticker_input.splitlines()

        with st.spinner("Sentinel is scanning your watchlist..."):
            results = scan_tickers(tickers)

        st.divider()

        st.header("🛰 Ranked Results")

        df = pd.DataFrame(results)

        display_columns = [
            "ticker",
            "name",
            "overall",
            "fortress",
            "growth",
            "momentum",
            "valuation",
            "risk",
            "price",
            "pe_ratio",
            "six_month_return",
            "one_year_return"
        ]

        st.dataframe(
            df[display_columns],
            use_container_width=True
        )

        watchlist_csv = convert_df_to_csv(df[display_columns])

        st.download_button(
            label="Download Watchlist Scan as CSV",
            data=watchlist_csv,
            file_name="sentinel_watchlist_scan.csv",
            mime="text/csv"
        )

        st.divider()

        st.header("🏆 Top Sentinel Picks")

        top_results = results[:3]

        for index, stock in enumerate(top_results, start=1):
            st.subheader(f"{index}. {stock['ticker']} — {stock['overall']}/100")

            st.write(f"**Company:** {stock['name']}")
            st.write(f"**Fortress:** {stock['fortress']}/100")
            st.write(f"**Growth:** {stock['growth']}/100")
            st.write(f"**Momentum:** {stock['momentum']}/100")
            st.write(f"**Valuation:** {stock['valuation']}/100")
            st.write(f"**Risk:** {stock['risk']}/100")
            st.divider()


# ==========================================================
# TAB 3: PORTFOLIO GUARDIAN
# ==========================================================

with tab3:
    st.header("🛡 Portfolio Guardian")

    st.write(
        "Enter your holdings as ticker and dollar value. "
        "Example: `MSFT, 500` means you have $500 invested in MSFT."
    )

    portfolio_input = st.text_area(
        "Portfolio Holdings",
        value="MSFT, 500\nAAPL, 300\nNVDA, 700\nGME, 100\nBABA, 200",
        height=180
    )

    portfolio_button = st.button("Analyze Portfolio", key="portfolio_button")

    if portfolio_button:
        with st.spinner("Sentinel is analyzing your portfolio..."):
            portfolio = analyze_portfolio(portfolio_input)

        st.divider()

        st.header("🛰 Portfolio Overview")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Total Portfolio Value", f"${portfolio['total_value']}")

        with col2:
            st.metric("Portfolio Score", f"{portfolio['portfolio_score']}/100")

        with col3:
            st.metric("Portfolio Risk", f"{portfolio['portfolio_risk']}/100")

        st.progress(int(portfolio["portfolio_score"]) / 100)

        st.divider()

        st.header("🛡 Portfolio Warnings")

        st.warning(portfolio["concentration_warning"])

        largest = portfolio["largest_holding"]
        highest_risk = portfolio["highest_risk"]
        best = portfolio["best_score"]

        col1, col2, col3 = st.columns(3)

        with col1:
            if largest:
                st.subheader("Largest Holding")
                st.write(f"**{largest['ticker']}**")
                st.write(f"{largest['weight']}% of portfolio")

        with col2:
            if highest_risk:
                st.subheader("Highest Risk")
                st.write(f"**{highest_risk['ticker']}**")
                st.write(f"Risk: {highest_risk['risk']}/100")

        with col3:
            if best:
                st.subheader("Best Score")
                st.write(f"**{best['ticker']}**")
                st.write(f"Score: {best['overall']}/100")

        st.divider()

        st.header("📊 Holdings Breakdown")

        df = pd.DataFrame(portfolio["holdings"])

        display_columns = [
            "ticker",
            "name",
            "value",
            "weight",
            "overall",
            "fortress",
            "growth",
            "momentum",
            "valuation",
            "risk"
        ]

        st.dataframe(
            df[display_columns],
            use_container_width=True
        )

        portfolio_csv = convert_df_to_csv(df[display_columns])

        st.download_button(
            label="Download Portfolio Report as CSV",
            data=portfolio_csv,
            file_name="sentinel_portfolio_report.csv",
            mime="text/csv"
        )


# ==========================================================
# TAB 4: ANALYSIS HISTORY
# ==========================================================

with tab4:
    st.header("💾 Analysis History")

    st.write(
        "This shows your most recent saved Sentinel analyses from the local SQLite database."
    )

    history_limit = st.slider(
        "Number of records to show",
        min_value=10,
        max_value=200,
        value=50,
        step=10
    )

    refresh_button = st.button("Load History", key="history_button")

    if refresh_button:
        history = get_analysis_history(limit=history_limit)

        if len(history) == 0:
            st.warning("No saved analyses found yet. Run a stock analysis first.")
        else:
            df = pd.DataFrame(history)

            st.dataframe(
                df,
                use_container_width=True
            )

            history_csv = convert_df_to_csv(df)

            st.download_button(
                label="Download Analysis History as CSV",
                data=history_csv,
                file_name="sentinel_analysis_history.csv",
                mime="text/csv"
            )

            st.divider()

            st.header("📊 Score History Summary")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("Saved Analyses", len(df))

            with col2:
                st.metric("Average Score", round(df["overall"].mean(), 1))

            with col3:
                best_row = df.loc[df["overall"].idxmax()]
                st.metric(
                    "Best Saved Score",
                    f"{best_row['ticker']} — {best_row['overall']}/100"
                )

            st.divider()

            st.header("📈 Recent Overall Scores")

            chart_df = df[["timestamp", "ticker", "overall"]].copy()
            chart_df["label"] = chart_df["timestamp"] + " - " + chart_df["ticker"]

            st.line_chart(
                chart_df.set_index("label")["overall"]
            )