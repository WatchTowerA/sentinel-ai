from backend.market_data import get_company_data
from backend.scoring import calculate_score


print("""
================================
        🛰 SENTINEL AI
   MARKET INTELLIGENCE SYSTEM
================================
""")


ticker = input("Enter stock ticker: ").upper()


try:
    data = get_company_data(ticker)

    print("\nDEBUG: Market data loaded")

    score = calculate_score(data)

    print("\nDEBUG: Score calculated")


    print("""
================================
        COMPANY REPORT
================================
""")


    print(f"""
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


🛰 SENTINEL SCORE:
{score}/100
""")


except Exception as e:
    print("\n⚠ Sentinel encountered an error:")
    print(e)