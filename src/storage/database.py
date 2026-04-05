import os

import duckdb
from pathlib import Path

DATA_DIR = "/home/user/github/meus-projetos/data-trend-intel/data"
DB_PATH = os.path.join(DATA_DIR, "trends.duckdb")

def get_connection():
    os.makedirs(DATA_DIR, exist_ok=True)
    return duckdb.connect(DB_PATH)

def initialize(conn: duckdb.DuckDBPyConnection):
    with open("src/storage/schema.sql", "r") as f:
        conn.execute(f.read())