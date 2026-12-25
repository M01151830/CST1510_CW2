
import sqlite3
from pathlib import Path
import pandas as pd

DB_PATH = Path(__file__).parent.parent / "DATA" / "app.db"


def connect_database(path=DB_PATH):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(path)

    cur = conn.cursor()
    cur.execute("""
        SELECT name FROM sqlite_master
        WHERE type='table' AND name='records'
    """)

    if cur.fetchone() is None:
        csv_file = path.parent / "raw.csv"

        if csv_file.exists():
            df = pd.read_csv(csv_file)
            df.to_sql("records", conn, if_exists="fail", index=False)

    return conn
