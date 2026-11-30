"""Завдання 3. Модуль load: функції для завантаження у базу даних (SQLite) і файли."""
import sqlite3

import pandas as pd


def to_sqlite(df: pd.DataFrame, db_path: str, table: str, if_exists: str = "replace") -> int:
    with sqlite3.connect(db_path) as conn:
        df.to_sql(table, conn, if_exists=if_exists, index=False)
        return conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]


def to_parquet(df: pd.DataFrame, path: str) -> None:
    df.to_parquet(path, index=False)


def read_table(db_path: str, table: str) -> pd.DataFrame:
    with sqlite3.connect(db_path) as conn:
        return pd.read_sql(f"SELECT * FROM {table}", conn)
