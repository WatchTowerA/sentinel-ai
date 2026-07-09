import yfinance as yf


def get_company_data(ticker):

    stock = yf.Ticker(ticker)

    info = stock.info

    company = {
        "name": info.get("longName", "Unknown"),
        "price": info.get("currentPrice", "Unavailable"),
        "market_cap": info.get("marketCap", "Unavailable"),
        "pe_ratio": info.get("trailingPE", "Unavailable"),
        "profit_margin": info.get("profitMargins", "Unavailable"),
        "revenue_growth": info.get("revenueGrowth", "Unavailable")
    }

    return company