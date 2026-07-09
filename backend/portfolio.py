from backend.market_data import get_company_data
from backend.analysis import analyze_company


def analyze_portfolio(portfolio_text, profile_name="Balanced"):
    holdings = []
    total_value = 0

    lines = portfolio_text.splitlines()

    for line in lines:
        if "," not in line:
            continue

        ticker, value = line.split(",", 1)

        ticker = ticker.strip().upper()

        try:
            value = float(value.strip())
        except ValueError:
            continue

        if ticker == "" or value <= 0:
            continue

        holdings.append({
            "ticker": ticker,
            "value": value
        })

        total_value += value

    results = []

    for holding in holdings:
        ticker = holding["ticker"]
        value = holding["value"]

        try:
            data = get_company_data(ticker)
            analysis = analyze_company(data, profile_name)

            weight = (value / total_value) * 100 if total_value > 0 else 0

            results.append({
                "ticker": ticker,
                "name": data["name"],
                "profile": analysis["profile"],
                "value": value,
                "weight": round(weight, 2),
                "overall": analysis["overall"],
                "fortress": analysis["fortress"],
                "growth": analysis["growth"],
                "momentum": analysis["momentum"],
                "valuation": analysis["valuation"],
                "risk": analysis["risk"]
            })

        except Exception as e:
            results.append({
                "ticker": ticker,
                "name": "Error",
                "profile": profile_name,
                "value": value,
                "weight": round((value / total_value) * 100, 2) if total_value > 0 else 0,
                "overall": 0,
                "fortress": 0,
                "growth": 0,
                "momentum": 0,
                "valuation": 0,
                "risk": 100,
                "error": str(e)
            })

    portfolio_score = 0
    portfolio_risk = 0

    for stock in results:
        weight_decimal = stock["weight"] / 100

        portfolio_score += stock["overall"] * weight_decimal
        portfolio_risk += stock["risk"] * weight_decimal

    largest_holding = None
    highest_risk = None
    best_score = None

    if results:
        largest_holding = max(results, key=lambda x: x["weight"])
        highest_risk = max(results, key=lambda x: x["risk"])
        best_score = max(results, key=lambda x: x["overall"])

    concentration_warning = "No major concentration risk detected."

    if largest_holding and largest_holding["weight"] > 40:
        concentration_warning = (
            f"High concentration risk detected. "
            f"{largest_holding['ticker']} is {largest_holding['weight']}% of the portfolio."
        )
    elif largest_holding and largest_holding["weight"] > 25:
        concentration_warning = (
            f"Moderate concentration risk detected. "
            f"{largest_holding['ticker']} is {largest_holding['weight']}% of the portfolio."
        )

    return {
        "profile": profile_name,
        "total_value": round(total_value, 2),
        "portfolio_score": round(portfolio_score, 1),
        "portfolio_risk": round(portfolio_risk, 1),
        "largest_holding": largest_holding,
        "highest_risk": highest_risk,
        "best_score": best_score,
        "concentration_warning": concentration_warning,
        "holdings": results
    }