"""Завдання 3. ETL-пайплайн, зібраний із трьох модулів: extract → transform → load.
Запуск: python task3_pipeline.py"""
import extract
import transform
import load

DB = "data/warehouse.db"

if __name__ == "__main__":
    # E: вилучення
    raw = extract.from_csv("data/sales.csv")
    print("Вилучено рядків:", len(raw))
    print("Пропуски в обов'язкових полях:", extract.check_required(raw, ["order_id", "price"]))

    # T: трансформація
    df = transform.clean(raw)
    df = transform.double_column(df, "price")
    df = transform.add_total(df)

    # L: завантаження в базу даних і в Parquet
    rows = load.to_sqlite(df, DB, "sales")
    load.to_parquet(df, "data/sales_clean.parquet")
    print(f"Завантажено у {DB}, таблиця sales: {rows} рядків")
    print(load.read_table(DB, "sales"))
