import sys
import os
import streamlit as st
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from backend.market_data import get_company_data
from backend.analysis import analyze_company
from backend.report import generate_report
from backend.scanner import scan_tickers
from backend.explainability import generate_score_reasons
from backend.portfolio import analyze_portfolio
from backend.storage import save_stock_analysis, get_analysis_history
from backend.comparison import compare_stocks


st.set_page_config(
    page_title="Sentinel AI",
    page_icon="🛰",
    layout="wide"
)


PROFILES = ["Balanced", "Conservative", "Growth", "Speculative"]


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

st.warning(
    "Sentinel is for educational and research purposes only. "
    "It does not provide financial advice, buy/sell recommendations, "
    "or guaranteed investment outcomes."
)

st.info(
    "AI-written reports are disabled for this beta release. "
    "Sentinel is currently using rule-based scoring and market data analysis."
)

st.write(
    "Sentinel analyzes company fundamentals, momentum, valuation, risk, "
    "watchlists, portfolios, saved history, stock comparisons, and investor profiles."
)


with st.expander("Investor Profile Guide"):
    st.write("""
**Balanced** — Uses a moderate mix of fortress, growth, momentum, valuation, and risk.

**Conservative** — Prioritizes fortress strength, valuation, and lower risk.

**Growth** — Prioritizes revenue growth and price momentum.

**Speculative** — Prioritizes momentum and upside potential while tolerating more risk.
""")


tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Single Stock Analysis",
    "Watchlist Scanner",
    "Portfolio Guardian",
    "Analysis History",
    "Stock Comparison"
])


# ==========================================================
# TAB 1: SINGLE STOCK ANALYSIS
# ==========================================================

with tab1:
    ticker = st.text_input("Enter stock ticker", value="MSFT").upper()

    profile = st.selectbox(
        "Investor Profile",
        PROFILES,
        index=0,
        key="single_profile"
    )

    analyze_button = st.button("Analyze Stock", key="single_stock_button")

    if analyze_button:
        try:
            with st.spinner("Sentinel is gathering market data..."):
                data = get_company_data(ticker)

            with st.spinner("Sentinel is calculating scores..."):
                analysis = analyze_company(data, profile)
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

            st.write(f"**Investor Profile:** {analysis.get('profile', profile)}")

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

        except Exception as e:
            st.error("Sentinel encountered an error.")
            st.write(e)


# ==========================================================
# TAB 2: WATCHLIST SCANNER
# ==========================================================

with tab2:
    st.header("📡 Watchlist Scanner")

    watchlist_profile = st.selectbox(
        "Investor Profile",
        PROFILES,
        index=0,
        key="watchlist_profile"
    )

    st.write(
        "Enter multiple stock tickers. Sentinel will analyze and rank them "
        "by final score using the selected investor profile."
    )

    ticker_input = st.text_area(
        "Tickers",
        value="MSFT\nAAPL\nNVDA\nAMD\nBABA",
        height=180
    )

    scan_button = st.button("Scan Watchlist", key="watchlist_button")

    if scan_button:
        tickers = ticker_input.splitlines()

        with st.spinner("Sentinel is scanning your watchlist..."):
            results = scan_tickers(tickers, watchlist_profile)

        st.divider()

        st.header("🛰 Ranked Results")
        st.write(f"**Investor Profile:** {watchlist_profile}")
        st.success("Watchlist scan complete.")

        df = pd.DataFrame(results)

        desired_columns = [
            "ticker",
            "name",
            "profile",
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

        display_columns = [column for column in desired_columns if column in df.columns]

        st.dataframe(
            df[display_columns],
            use_container_width=True
        )

        watchlist_csv = convert_df_to_csv(df[display_columns])

        st.download_button(
            label="Download Watchlist Scan as CSV",
            data=watchlist_csv,
            file_name=f"sentinel_watchlist_scan_{watchlist_profile.lower()}.csv",
            mime="text/csv"
        )

        st.divider()

        st.header("🏆 Top Sentinel Picks")

        top_results = results[:3]

        for index, stock in enumerate(top_results, start=1):
            st.subheader(f"{index}. {stock['ticker']} — {stock['overall']}/100")

            st.write(f"**Company:** {stock['name']}")
            st.write(f"**Profile:** {stock.get('profile', watchlist_profile)}")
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

    portfolio_profile = st.selectbox(
        "Investor Profile",
        PROFILES,
        index=0,
        key="portfolio_profile"
    )

    st.write(
        "Enter your holdings as ticker and dollar value. "
        "Example: `MSFT, 500` means you have $500 invested in MSFT."
    )

    portfolio_input = st.text_area(
        "Portfolio Holdings",
        value="MSFT, 500\nAAPL, 300\nNVDA, 700\nAMD, 200\nBABA, 200",
        height=180
    )

    portfolio_button = st.button("Analyze Portfolio", key="portfolio_button")

    if portfolio_button:
        with st.spinner("Sentinel is analyzing your portfolio..."):
            portfolio = analyze_portfolio(portfolio_input, portfolio_profile)

        st.divider()

        st.header("🛰 Portfolio Overview")
        st.write(f"**Investor Profile:** {portfolio.get('profile', portfolio_profile)}")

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

        desired_columns = [
            "ticker",
            "name",
            "profile",
            "value",
            "weight",
            "overall",
            "fortress",
            "growth",
            "momentum",
            "valuation",
            "risk"
        ]

        display_columns = [column for column in desired_columns if column in df.columns]

        st.dataframe(
            df[display_columns],
            use_container_width=True
        )

        portfolio_csv = convert_df_to_csv(df[display_columns])

        st.download_button(
            label="Download Portfolio Report as CSV",
            data=portfolio_csv,
            file_name=f"sentinel_portfolio_report_{portfolio_profile.lower()}.csv",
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


# ==========================================================
# TAB 5: STOCK COMPARISON
# ==========================================================

with tab5:
    st.header("⚖ Stock Comparison")

    comparison_profile = st.selectbox(
        "Investor Profile",
        PROFILES,
        index=0,
        key="comparison_profile"
    )

    st.write(
        "Compare two stocks side-by-side. Sentinel will analyze both companies "
        "using the selected investor profile."
    )

    col1, col2 = st.columns(2)

    with col1:
        compare_ticker_one = st.text_input(
            "First stock",
            value="MSFT",
            key="compare_stock_one"
        ).upper()

    with col2:
        compare_ticker_two = st.text_input(
            "Second stock",
            value="AAPL",
            key="compare_stock_two"
        ).upper()

    compare_button = st.button("Compare Stocks", key="compare_button")

    if compare_button:
        try:
            with st.spinner("Sentinel is comparing both stocks..."):
                comparison = compare_stocks(
                    compare_ticker_one,
                    compare_ticker_two,
                    comparison_profile
                )

            stock_one = comparison["stock_one"]
            stock_two = comparison["stock_two"]
            winner = comparison["winner"]
            loser = comparison["loser"]

            st.divider()

            st.header(f"{stock_one['ticker']} vs {stock_two['ticker']}")
            st.write(f"**Investor Profile:** {comparison.get('profile', comparison_profile)}")

            col1, col2 = st.columns(2)

            with col1:
                st.subheader(f"{stock_one['name']} ({stock_one['ticker']})")
                st.metric("Final Score", f"{stock_one['overall']}/100")
                st.progress(int(stock_one["overall"]) / 100)

                st.write(f"**Price:** ${stock_one['price']}")
                st.write(f"**Market Cap:** {format_number(stock_one['market_cap'])}")
                st.write(f"**P/E Ratio:** {stock_one['pe_ratio']}")
                st.write(f"**Profit Margin:** {stock_one['profit_margin']}")
                st.write(f"**Revenue Growth:** {stock_one['revenue_growth']}")
                st.write(f"**6-Month Return:** {stock_one['six_month_return']}%")
                st.write(f"**1-Year Return:** {stock_one['one_year_return']}%")
                st.write(f"**Above 200-Day Avg:** {stock_one['above_200_day']}")

            with col2:
                st.subheader(f"{stock_two['name']} ({stock_two['ticker']})")
                st.metric("Final Score", f"{stock_two['overall']}/100")
                st.progress(int(stock_two["overall"]) / 100)

                st.write(f"**Price:** ${stock_two['price']}")
                st.write(f"**Market Cap:** {format_number(stock_two['market_cap'])}")
                st.write(f"**P/E Ratio:** {stock_two['pe_ratio']}")
                st.write(f"**Profit Margin:** {stock_two['profit_margin']}")
                st.write(f"**Revenue Growth:** {stock_two['revenue_growth']}")
                st.write(f"**6-Month Return:** {stock_two['six_month_return']}%")
                st.write(f"**1-Year Return:** {stock_two['one_year_return']}%")
                st.write(f"**Above 200-Day Avg:** {stock_two['above_200_day']}")

            st.divider()

            st.header("🛰 Sentinel Score Breakdown")

            comparison_data = {
                "Category": [
                    "Overall",
                    "Fortress",
                    "Growth",
                    "Momentum",
                    "Valuation",
                    "Risk"
                ],
                stock_one["ticker"]: [
                    stock_one["overall"],
                    stock_one["fortress"],
                    stock_one["growth"],
                    stock_one["momentum"],
                    stock_one["valuation"],
                    stock_one["risk"]
                ],
                stock_two["ticker"]: [
                    stock_two["overall"],
                    stock_two["fortress"],
                    stock_two["growth"],
                    stock_two["momentum"],
                    stock_two["valuation"],
                    stock_two["risk"]
                ]
            }

            comparison_df = pd.DataFrame(comparison_data)

            st.dataframe(
                comparison_df,
                use_container_width=True
            )

            comparison_csv = convert_df_to_csv(comparison_df)

            st.download_button(
                label="Download Comparison as CSV",
                data=comparison_csv,
                file_name=f"sentinel_comparison_{stock_one['ticker']}_vs_{stock_two['ticker']}_{comparison_profile.lower()}.csv",
                mime="text/csv"
            )

            st.divider()

            st.header("🏆 Sentinel Verdict")

            if winner is None:
                st.info(
                    f"{stock_one['ticker']} and {stock_two['ticker']} are currently tied "
                    f"with a Sentinel score of {stock_one['overall']}/100."
                )
            else:
                score_gap = round(winner["overall"] - loser["overall"], 1)

                st.success(
                    f"{winner['ticker']} currently scores higher than "
                    f"{loser['ticker']} by {score_gap} points "
                    f"under the {comparison_profile} profile."
                )

                st.write(f"**Winner:** {winner['ticker']} — {winner['overall']}/100")
                st.write(f"**Runner-up:** {loser['ticker']} — {loser['overall']}/100")

                st.write("### Why Sentinel favors this stock:")

                if winner["fortress"] > loser["fortress"]:
                    st.write("✓ Stronger financial fortress score.")

                if winner["growth"] > loser["growth"]:
                    st.write("✓ Stronger growth score.")

                if winner["momentum"] > loser["momentum"]:
                    st.write("✓ Stronger momentum score.")

                if winner["valuation"] > loser["valuation"]:
                    st.write("✓ More attractive valuation score.")

                if winner["risk"] < loser["risk"]:
                    st.write("✓ Lower risk score.")

                st.write(
                    "This is not a buy/sell recommendation. Sentinel is comparing "
                    "available data quality, financial strength, momentum, valuation, "
                    "and risk based on the selected investor profile."
                )

        except Exception as e:
            st.error("Sentinel encountered an error while comparing stocks.")
            st.write(e)