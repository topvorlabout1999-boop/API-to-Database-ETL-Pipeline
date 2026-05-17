import sqlite3
import pandas as pd
from config import DATABASE_FILE, CSV_EXPORT_FILE


def create_database():
    """
    สร้าง database และ table ถ้ายังไม่มี
    """

    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS crypto_prices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            api_id TEXT NOT NULL,
            symbol TEXT NOT NULL,
            price_usd REAL NOT NULL,
            collected_at TEXT NOT NULL,
            UNIQUE(symbol, collected_at)
        )
    """)

    conn.commit()
    conn.close()

    print("Database checked/created successfully")


def load_to_database(df):
    """
    Load step:
    บันทึกข้อมูล DataFrame ลง SQLite database
    """

    if df.empty:
        print("No data to load")
        return

    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()

    inserted_count = 0

    for _, row in df.iterrows():
        try:
            cursor.execute("""
                INSERT OR IGNORE INTO crypto_prices
                (api_id, symbol, price_usd, collected_at)
                VALUES (?, ?, ?, ?)
            """, (
                row["api_id"],
                row["symbol"],
                row["price_usd"],
                row["collected_at"]
            ))

            if cursor.rowcount > 0:
                inserted_count += 1

        except sqlite3.Error as error:
            print(f"Database insert error: {error}")

    conn.commit()
    conn.close()

    print(f"Loaded {inserted_count} new records into database")


def export_database_to_csv():
    """
    Export ข้อมูลทั้งหมดจาก database เป็น CSV
    """

    conn = sqlite3.connect(DATABASE_FILE)

    df = pd.read_sql_query(
        "SELECT * FROM crypto_prices ORDER BY collected_at DESC",
        conn
    )

    conn.close()

    df.to_csv(CSV_EXPORT_FILE, index=False, encoding="utf-8-sig")

    print(f"Data exported to CSV: {CSV_EXPORT_FILE}")