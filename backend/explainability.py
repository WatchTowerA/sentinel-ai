def generate_score_reasons(data, analysis):
    strengths = []
    weaknesses = []
    risks = []


    # Profitability
    profit_margin = data.get("profit_margin")

    if profit_margin != "Unavailable":
        if profit_margin > 0.25:
            strengths.append("Strong profit margin detected.")
        elif profit_margin > 0.10:
            strengths.append("Positive profitability detected.")
        elif profit_margin < 0:
            weaknesses.append("Company is currently unprofitable.")


    # Revenue growth
    revenue_growth = data.get("revenue_growth")

    if revenue_growth != "Unavailable":
        if revenue_growth > 0.20:
            strengths.append("Strong revenue growth detected.")
        elif revenue_growth > 0.10:
            strengths.append("Moderate revenue growth detected.")
        elif revenue_growth < 0:
            weaknesses.append("Revenue is declining.")


    # Valuation
    pe_ratio = data.get("pe_ratio")

    if pe_ratio != "Unavailable":
        if pe_ratio < 20:
            strengths.append("Valuation appears reasonable based on P/E ratio.")
        elif pe_ratio < 30:
            strengths.append("Valuation is acceptable but should be monitored.")
        elif pe_ratio > 50:
            risks.append("High P/E ratio may indicate valuation pressure.")


    # Momentum
    six_month_return = data.get("six_month_return")

    if six_month_return != "Unavailable":
        if six_month_return > 20:
            strengths.append("Strong 6-month price momentum detected.")
        elif six_month_return > 5:
            strengths.append("Positive 6-month price momentum detected.")
        elif six_month_return < -10:
            weaknesses.append("Weak 6-month price momentum detected.")

    above_200_day = data.get("above_200_day")

    if above_200_day != "Unavailable":
        if above_200_day is True:
            strengths.append("Price is above the 200-day average.")
        else:
            risks.append("Price is below the 200-day average.")


    # Risk interpretation
    if analysis["risk"] >= 70:
        risks.append("Overall risk profile is elevated.")
    elif analysis["risk"] <= 35:
        strengths.append("Overall risk profile appears manageable.")


    if len(strengths) == 0:
        strengths.append("No major strengths detected from available data.")

    if len(weaknesses) == 0:
        weaknesses.append("No major weaknesses detected from available data.")

    if len(risks) == 0:
        risks.append("No major risk flags detected from available data.")


    return {
        "strengths": strengths,
        "weaknesses": weaknesses,
        "risks": risks
    }