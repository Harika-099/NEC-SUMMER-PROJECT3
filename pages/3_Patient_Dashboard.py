import sqlite3
import pandas as pd

conn = sqlite3.connect("database.db")

for table in ["patients", "doctors", "appointments", "beds"]:
    try:
        df = pd.read_sql_query(f"SELECT * FROM {table} LIMIT 5", conn)
        print(f"\n===== {table.upper()} =====")
        print(df.columns.tolist())
    except Exception as e:
        print(table, e)

conn.close()