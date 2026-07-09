from backend.ai_brain import ask_sentinel


def generate_ai_report(company, analysis):
    prompt = f"""
You are Sentinel, an AI market intelligence system.

Analyze this company using the data below.

Company: {company['name']}

Financial Data:
- Current Price: {company['price']}
- Market Cap: {company['market_cap']}
- P/E Ratio: {company['pe_ratio']}
- Profit Margin: {company['profit_margin']}
- Revenue Growth: {company['revenue_growth']}
- 6-Month Return: {company['six_month_return']}%
- 1-Year Return: {company['one_year_return']}%
- Above 200-Day Average: {company['above_200_day']}

Sentinel Scores:
- Fortress: {analysis['fortress']}/100
- Growth Engine: {analysis['growth']}/100
- Momentum: {analysis['momentum']}/100
- Valuation: {analysis['valuation']}/100
- Risk: {analysis['risk']}/100
- Final Sentinel Score: {analysis['overall']}/100

Write a concise Sentinel-style report with:

1. Company Strengths
2. Weaknesses
3. Main Risks
4. Bull Case
5. Bear Case
6. Final Sentinel Verdict

Keep it clear, serious, and not too long.
Do not say "buy" or "sell."
"""

    return ask_sentinel(prompt)