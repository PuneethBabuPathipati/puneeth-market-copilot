import sqlite3

conn = sqlite3.connect("market_history.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS market_snapshots (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    snapshot_date TEXT,

    sp500 REAL,

    nasdaq REAL,

    dow REAL,

    gold REAL,

    brent REAL,

    bitcoin REAL
)
""")

conn.commit()

conn.close()

print("Table Created Successfully")
