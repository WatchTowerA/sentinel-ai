import sqlite3
from datetime import datetime


DATABASE_NAME = "analysis_history.db"


def create_database():
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS stock_analysis (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            ticker TEXT,
            company_name TEXT,
            price TEXT,
            market_cap TEXT,
            pe_ratio TEXT,
            profit_margin TEXT,
            revenue_growth TEXT,
            six_month_return TEXT,
            one_year_return TEXT,
            fortress REAL,
            growth REAL,
            momentum REAL,
            valuation REAL,
            risk REAL,
            overall REAL
        )
    """)

    connection.commit()
    connection.close()


def save_stock_analysis(ticker, data, analysis):
    create_database()

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO stock_analysis (
            timestamp,
            ticker,
            company_name,
            price,
            market_cap,
            pe_ratio,
            profit_margin,
            revenue_growth,
            six_month_return,
            one_year_return,
            fortress,
            growth,
            momentum,
            valuation,
            risk,
            overall
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        ticker,
        data["name"],
        str(data["price"]),
        str(data["market_cap"]),
        str(data["pe_ratio"]),
        str(data["profit_margin"]),
        str(data["revenue_growth"]),
        str(data["six_month_return"]),
        str(data["one_year_return"]),
        analysis["fortress"],
        analysis["growth"],
        analysis["momentum"],
        analysis["valuation"],
        analysis["risk"],
        analysis["overall"]
    ))

    connection.commit()
    connection.close()


def get_analysis_history(limit=50):
    create_database()

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            timestamp,
            ticker,
            company_name,
            price,
            pe_ratio,
            fortress,
            growth,
            momentum,
            valuation,
            risk,
            overall
        FROM stock_analysis
        ORDER BY id DESC
        LIMIT ?
    """, (limit,))

    rows = cursor.fetchall()
    connection.close()

    history = []

    for row in rows:
        history.append({
            "timestamp": row[0],
            "ticker": row[1],
            "company_name": row[2],
            "price": row[3],
            "pe_ratio": row[4],
            "fortress": row[5],
            "growth": row[6],
            "momentum": row[7],
            "valuation": row[8],
            "risk": row[9],
            "overall": row[10]
        })

    return history