import sqlite3
import pandas as pd

conn = sqlite3.connect("database.db")

for table in ["patients", "doctors", "appointments", "beds"]:
    try:
        df = pd.read_sql_query(
            f"SELECT * FROM {table} LIMIT 5",
            conn
        )

        print("\n" + "=" * 50)
        print(table.upper())
        print("=" * 50)

        print("Columns:")
        print(df.columns.tolist())

    except Exception as e:
        print(f"{table}: {e}")

conn.close()