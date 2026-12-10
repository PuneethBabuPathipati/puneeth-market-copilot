import sqlite3

DB_NAME = "market_history.db"

def get_connection():
    return sqlite3.connect(DB_NAME)
