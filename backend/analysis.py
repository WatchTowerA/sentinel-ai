def analyze_company(data):

    fortress = 50
    growth = 50
    valuation = 50
    risk = 50


    # Fortress Score
    if data["profit_margin"] != "Unavailable":
        if data["profit_margin"] > 0.25:
            fortress += 30
        elif data["profit_margin"] < 0:
            fortress -= 25


    # Growth Score
    if data["revenue_growth"] != "Unavailable":
        if data["revenue_growth"] > 0.15:
            growth += 35
        elif data["revenue_growth"] < 0:
            growth -= 20


    # Valuation Score
    if data["pe_ratio"] != "Unavailable":
        if data["pe_ratio"] < 25:
            valuation += 30
        elif data["pe_ratio"] > 50:
            valuation -= 25


    # Risk Score
    if data["pe_ratio"] != "Unavailable":
        if data["pe_ratio"] > 50:
            risk += 30
        elif data["pe_ratio"] < 25:
            risk -= 15


    fortress = max(0, min(fortress, 100))
    growth = max(0, min(growth, 100))
    valuation = max(0, min(valuation, 100))
    risk = max(0, min(risk, 100))


    overall = (
        fortress * 0.35 +
        growth * 0.30 +
        valuation * 0.20 +
        (100 - risk) * 0.15
    )


    return {
        "fortress": round(fortress, 1),
        "growth": round(growth, 1),
        "valuation": round(valuation, 1),
        "risk": round(risk, 1),
        "overall": round(overall, 1)
    }