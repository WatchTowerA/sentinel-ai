import yfinance as yf


def get_company_data(ticker):
    stock = yf.Ticker(ticker)

    info = stock.info
    history = stock.history(period="1y")

    current_price = info.get("currentPrice")

    if current_price is None and not history.empty:
        current_price = round(history["Close"].iloc[-1], 2)

    six_month_return = "Unavailable"
    one_year_return = "Unavailable"
    above_200_day = "Unavailable"

    if not history.empty and len(history) > 200:
        current_close = history["Close"].iloc[-1]

        six_month_price = history["Close"].iloc[-126]
        one_year_price = history["Close"].iloc[0]
        moving_average_200 = history["Close"].rolling(200).mean().iloc[-1]

        six_month_return = round(((current_close - six_month_price) / six_month_price) * 100, 2)
        one_year_return = round(((current_close - one_year_price) / one_year_price) * 100, 2)
        above_200_day = bool(current_close > moving_average_200)

    company = {
        "name": info.get("longName", "Unknown"),
        "price": current_price if current_price is not None else "Unavailable",
        "market_cap": info.get("marketCap", "Unavailable"),
        "pe_ratio": info.get("trailingPE", "Unavailable"),
        "profit_margin": info.get("profitMargins", "Unavailable"),
        "revenue_growth": info.get("revenueGrowth", "Unavailable"),
        "six_month_return": six_month_return,
        "one_year_return": one_year_return,
        "above_200_day": above_200_day,
        "history": history
    }

    return company