"""Завдання 3. Модуль extract: функції для вилучення даних із джерел."""
import json
from typing import Dict, List

import pandas as pd
import requests


def from_csv(path: str) -> pd.DataFrame:
    return pd.read_csv(path)


def from_json_file(path: str) -> pd.DataFrame:
    with open(path, encoding="utf-8") as f:
        return pd.json_normalize(json.load(f))


def from_api(url: str, timeout: int = 10) -> pd.DataFrame:
    response = requests.get(url, timeout=timeout)
    response.raise_for_status()
    data = response.json()
    return pd.json_normalize(data if isinstance(data, list) else [data])


def check_required(df: pd.DataFrame, required: List[str]) -> Dict[str, int]:
    """Скільки пропусків у кожному обов'язковому полі (відсутнє поле = усі рядки)."""
    return {c: (int(df[c].isna().sum()) if c in df.columns else len(df)) for c in required}
