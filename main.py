from backend.market_data import get_company_data
from backend.analysis import analyze_company
from backend.report import generate_report
from backend.ai_report import generate_ai_report
from backend.explainability import generate_score_reasons
from backend.storage import save_stock_analysis


print("""
================================
        🛰 SENTINEL AI
   MARKET INTELLIGENCE SYSTEM
================================
""")


ticker = input("Enter stock ticker: ").upper()


try:
    data = get_company_data(ticker)

    analysis = analyze_company(data)

    reasons = generate_score_reasons(data, analysis)

    report = generate_report(data, analysis)

    ai_report = generate_ai_report(data, analysis)

    save_stock_analysis(ticker, data, analysis)


    print(f"""
================================
        COMPANY REPORT
================================

Company:
{data['name']}

Ticker:
{ticker}

Current Price:
${data['price']}

Market Cap:
{data['market_cap']}

P/E Ratio:
{data['pe_ratio']}

Profit Margin:
{data['profit_margin']}

Revenue Growth:
{data['revenue_growth']}

6-Month Return:
{data['six_month_return']}%

1-Year Return:
{data['one_year_return']}%

Above 200-Day Average:
{data['above_200_day']}


================================
      🛰 SENTINEL RATING
================================

🏰 Fortress:
{analysis['fortress']}/100

🚀 Growth Engine:
{analysis['growth']}/100

⚔ Momentum:
{analysis['momentum']}/100

💰 Valuation:
{analysis['valuation']}/100

⚠ Risk:
{analysis['risk']}/100


FINAL SENTINEL SCORE:

{analysis['overall']}/100

""")


    print("""
================================
      🔎 SCORE EXPLANATION
================================
""")

    print("Strengths:")
    for item in reasons["strengths"]:
        print("✓", item)

    print("\nWeaknesses:")
    for item in reasons["weaknesses"]:
        print("–", item)

    print("\nRisk Flags:")
    for item in reasons["risks"]:
        print("⚠", item)


    print(report)


    print("""
================================
      🤖 MISTRAL AI ANALYSIS
================================
""")

    print(ai_report)


    print("""
================================
      💾 SENTINEL MEMORY
================================

Analysis saved to local database.
""")


except Exception as e:
    print("\n⚠ Sentinel encountered an error:")
    print(e)