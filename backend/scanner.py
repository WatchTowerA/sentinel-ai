from backend.market_data import get_company_data
from backend.analysis import analyze_company


def scan_tickers(tickers, profile_name="Balanced"):
    results = []

    for ticker in tickers:
        ticker = ticker.strip().upper()

        if ticker == "":
            continue

        try:
            data = get_company_data(ticker)
            analysis = analyze_company(data, profile_name)

            results.append({
                "ticker": ticker,
                "name": data["name"],
                "profile": analysis["profile"],
                "price": data["price"],
                "pe_ratio": data["pe_ratio"],
                "six_month_return": data["six_month_return"],
                "one_year_return": data["one_year_return"],
                "fortress": analysis["fortress"],
                "growth": analysis["growth"],
                "momentum": analysis["momentum"],
                "valuation": analysis["valuation"],
                "risk": analysis["risk"],
                "overall": analysis["overall"]
            })

        except Exception as e:
            results.append({
                "ticker": ticker,
                "name": "Error",
                "profile": profile_name,
                "price": "Unavailable",
                "pe_ratio": "Unavailable",
                "six_month_return": "Unavailable",
                "one_year_return": "Unavailable",
                "fortress": 0,
                "growth": 0,
                "momentum": 0,
                "valuation": 0,
                "risk": 100,
                "overall": 0,
                "error": str(e)
            })

    results = sorted(results, key=lambda x: x["overall"], reverse=True)

    return results