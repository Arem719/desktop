"""Завдання 3. Модуль transform: функції для трансформації даних."""
import pandas as pd


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Прибирає дублікати, порожні рядки і зайві пробіли в назвах колонок."""
    df = df.copy()
    df.columns = [c.strip().lower() for c in df.columns]
    return df.drop_duplicates().dropna(how="all").reset_index(drop=True)


def double_column(df: pd.DataFrame, column: str) -> pd.DataFrame:
    df = df.copy()
    df[f"{column}_doubled"] = df[column] * 2
    return df


def add_total(df: pd.DataFrame, qty: str = "quantity", price: str = "price") -> pd.DataFrame:
    df = df.copy()
    df["total"] = df[qty] * df[price]
    return df
