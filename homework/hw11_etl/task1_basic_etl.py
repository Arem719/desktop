"""Завдання 1. Базовий ETL-скрипт:
1) завантажує дані з CSV;
2) додає новий стовпець з подвоєними значеннями існуючої колонки;
3) зберігає результат у Parquet.
Запуск: python task1_basic_etl.py [вхідний.csv] [колонка] [вихідний.parquet]"""
import sys
import pandas as pd


def extract(path: str) -> pd.DataFrame:
    return pd.read_csv(path)


def transform(df: pd.DataFrame, column: str) -> pd.DataFrame:
    if column not in df.columns:
        raise KeyError(f"Колонки '{column}' немає. Є: {list(df.columns)}")
    df = df.copy()
    df[f"{column}_doubled"] = df[column] * 2
    return df


def load(df: pd.DataFrame, path: str) -> None:
    df.to_parquet(path, index=False)


if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else "data/sales.csv"
    col = sys.argv[2] if len(sys.argv) > 2 else "price"
    dst = sys.argv[3] if len(sys.argv) > 3 else "data/sales_doubled.parquet"
    df = transform(extract(src), col)
    load(df, dst)
    print(df)
    print(f"\nЗбережено у {dst}. Перевірка читанням:")
    print(pd.read_parquet(dst).head())
