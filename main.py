from backend.market_data import get_company_data
from backend.analysis import analyze_company
from backend.report import generate_report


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

    report = generate_report(data, analysis)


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


================================
      🛰 SENTINEL RATING
================================

🏰 Fortress:
{analysis['fortress']}/100

🚀 Growth Engine:
{analysis['growth']}/100

💰 Valuation:
{analysis['valuation']}/100

⚠ Risk:
{analysis['risk']}/100


FINAL SENTINEL SCORE:

{analysis['overall']}/100

""")


    print(report)


except Exception as e:
    print("\n⚠ Sentinel encountered an error:")
    print(e)