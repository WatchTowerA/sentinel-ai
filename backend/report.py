def generate_report(company, analysis):

    if analysis["fortress"] >= 75:
        fortress_text = "Strong financial foundation detected."
    else:
        fortress_text = "Financial durability requires monitoring."


    if analysis["growth"] >= 75:
        growth_text = "Strong growth characteristics detected."
    else:
        growth_text = "Growth profile is moderate."


    if analysis["valuation"] >= 75:
        valuation_text = "Valuation appears attractive."
    else:
        valuation_text = "Valuation may require caution."


    if analysis["risk"] < 50:
        risk_text = "Risk profile appears manageable."
    else:
        risk_text = "Higher risk factors detected."


    return f"""
================================
     🛰 SENTINEL VERDICT
================================

🏰 Fortress:
{fortress_text}

🚀 Growth:
{growth_text}

💰 Valuation:
{valuation_text}

⚠ Risk:
{risk_text}


FINAL SENTINEL RATING:

{analysis['overall']}/100


Sentinel Recommendation:

Based on available financial data,
this company receives a
{analysis['overall']}/100 confidence rating.
"""