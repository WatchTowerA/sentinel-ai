def calculate_score(data):

    score = 50

    # Profitability
    if data["profit_margin"] != "Unavailable":
        if data["profit_margin"] > 0.20:
            score += 15
        elif data["profit_margin"] < 0:
            score -= 15

    # Revenue Growth
    if data["revenue_growth"] != "Unavailable":
        if data["revenue_growth"] > 0.10:
            score += 15
        elif data["revenue_growth"] < 0:
            score -= 10

    # Valuation
    if data["pe_ratio"] != "Unavailable":
        if data["pe_ratio"] < 25:
            score += 10
        elif data["pe_ratio"] > 50:
            score -= 10

    # Keep score between 0-100
    score = max(0, min(score, 100))

    return score