from backend.market_data import get_company_data
from backend.analysis import analyze_company


def compare_stocks(ticker_one, ticker_two, profile_name="Balanced"):
    ticker_one = ticker_one.strip().upper()
    ticker_two = ticker_two.strip().upper()

    data_one = get_company_data(ticker_one)
    data_two = get_company_data(ticker_two)

    analysis_one = analyze_company(data_one, profile_name)
    analysis_two = analyze_company(data_two, profile_name)

    stock_one = {
        "ticker": ticker_one,
        "name": data_one["name"],
        "profile": analysis_one["profile"],
        "price": data_one["price"],
        "market_cap": data_one["market_cap"],
        "pe_ratio": data_one["pe_ratio"],
        "profit_margin": data_one["profit_margin"],
        "revenue_growth": data_one["revenue_growth"],
        "six_month_return": data_one["six_month_return"],
        "one_year_return": data_one["one_year_return"],
        "above_200_day": data_one["above_200_day"],
        "fortress": analysis_one["fortress"],
        "growth": analysis_one["growth"],
        "momentum": analysis_one["momentum"],
        "valuation": analysis_one["valuation"],
        "risk": analysis_one["risk"],
        "overall": analysis_one["overall"],
    }

    stock_two = {
        "ticker": ticker_two,
        "name": data_two["name"],
        "profile": analysis_two["profile"],
        "price": data_two["price"],
        "market_cap": data_two["market_cap"],
        "pe_ratio": data_two["pe_ratio"],
        "profit_margin": data_two["profit_margin"],
        "revenue_growth": data_two["revenue_growth"],
        "six_month_return": data_two["six_month_return"],
        "one_year_return": data_two["one_year_return"],
        "above_200_day": data_two["above_200_day"],
        "fortress": analysis_two["fortress"],
        "growth": analysis_two["growth"],
        "momentum": analysis_two["momentum"],
        "valuation": analysis_two["valuation"],
        "risk": analysis_two["risk"],
        "overall": analysis_two["overall"],
    }

    if stock_one["overall"] > stock_two["overall"]:
        winner = stock_one
        loser = stock_two
    elif stock_two["overall"] > stock_one["overall"]:
        winner = stock_two
        loser = stock_one
    else:
        winner = None
        loser = None

    return {
        "profile": profile_name,
        "stock_one": stock_one,
        "stock_two": stock_two,
        "winner": winner,
        "loser": loser,
    }