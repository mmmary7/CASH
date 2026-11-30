import os
import sqlite3
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "cash.db")
EXPORT_DIR = os.path.join(BASE_DIR, "exports")

os.makedirs(EXPORT_DIR, exist_ok=True)

tables = ["clients", "cashback_categories", "transactions"]

conn = sqlite3.connect(DB_PATH)
try:
    for table in tables:
        df = pd.read_sql(f"SELECT * FROM {table}", conn)
        out_path = os.path.join(EXPORT_DIR, f"{table}.csv")
        df.to_csv(out_path, index=False, encoding="utf-8")
        print(f"Выгружено {len(df)} строк -> {out_path}")
finally:
    conn.close()