import duckdb
import pandas as pd
import json
import os
from uuid import uuid4

DB_FILE = "data/logs.duckdb"

def create_duckdb():
    if not os.path.exists("data"):
        os.makedirs("data")

    conn = duckdb.connect(DB_FILE)

    # Read logs from JSON
    with open("logs/sample_logs.json") as f:
        logs = json.load(f)

    df = pd.DataFrame(logs)

    # Add UUID column
    df['id'] = [str(uuid4()) for _ in range(len(df))]

    # Optional: embedding placeholder (we will generate embeddings later)
    df['embedding'] = None

    # Create DuckDB table
    conn.execute("DROP TABLE IF EXISTS logs_meta")
    conn.execute("CREATE TABLE logs_meta AS SELECT * FROM df")

    conn.close()
    print("DuckDB setup complete. Logs ingested!")

if __name__ == "__main__":
    create_duckdb()
