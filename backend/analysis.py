from backend.profiles import get_profile_weights


def analyze_company(data, profile_name="Balanced"):

    fortress = 50
    growth = 50
    valuation = 50
    momentum = 50
    risk = 50


    # Fortress Score
    if data["profit_margin"] != "Unavailable":
        if data["profit_margin"] > 0.25:
            fortress += 30
        elif data["profit_margin"] > 0.10:
            fortress += 15
        elif data["profit_margin"] < 0:
            fortress -= 25


    # Growth Score
    if data["revenue_growth"] != "Unavailable":
        if data["revenue_growth"] > 0.20:
            growth += 35
        elif data["revenue_growth"] > 0.10:
            growth += 20
        elif data["revenue_growth"] < 0:
            growth -= 20


    # Valuation Score
    if data["pe_ratio"] != "Unavailable":
        if data["pe_ratio"] < 20:
            valuation += 35
        elif data["pe_ratio"] < 30:
            valuation += 20
        elif data["pe_ratio"] > 50:
            valuation -= 25


    # Momentum Score
    if data["six_month_return"] != "Unavailable":
        if data["six_month_return"] > 20:
            momentum += 30
        elif data["six_month_return"] > 5:
            momentum += 15
        elif data["six_month_return"] < -10:
            momentum -= 20

    if data["above_200_day"] != "Unavailable":
        if data["above_200_day"] is True:
            momentum += 15
        else:
            momentum -= 15


    # Risk Score
    if data["pe_ratio"] != "Unavailable":
        if data["pe_ratio"] > 50:
            risk += 30
        elif data["pe_ratio"] < 25:
            risk -= 15

    if data["six_month_return"] != "Unavailable":
        if data["six_month_return"] < -20:
            risk += 25
        elif data["six_month_return"] > 40:
            risk += 10


    fortress = max(0, min(fortress, 100))
    growth = max(0, min(growth, 100))
    valuation = max(0, min(valuation, 100))
    momentum = max(0, min(momentum, 100))
    risk = max(0, min(risk, 100))


    weights = get_profile_weights(profile_name)

    overall = (
        fortress * weights["fortress"] +
        growth * weights["growth"] +
        momentum * weights["momentum"] +
        valuation * weights["valuation"] +
        (100 - risk) * weights["risk"]
    )


    return {
        "profile": profile_name,
        "fortress": round(fortress, 1),
        "growth": round(growth, 1),
        "valuation": round(valuation, 1),
        "momentum": round(momentum, 1),
        "risk": round(risk, 1),
        "overall": round(overall, 1)
    }