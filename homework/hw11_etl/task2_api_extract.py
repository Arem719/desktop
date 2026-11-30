"""Завдання 2. Функція, яка:
1) вилучає дані з API (JSON);
2) зберігає проміжні результати у JSON-файл;
3) перевіряє валідність даних (наявність обов'язкових полів).
Запуск: python task2_api_extract.py [URL]"""
import json
import sys
from typing import Dict, List, Tuple

import requests

DEFAULT_URL = "https://jsonplaceholder.typicode.com/users"
REQUIRED_FIELDS = ["id", "name", "email"]


def fetch_json(url: str, timeout: int = 10):
    response = requests.get(url, timeout=timeout)
    response.raise_for_status()
    return response.json()


def save_json(data, path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def validate(records: List[Dict], required: List[str]) -> Tuple[List[Dict], List[Dict]]:
    """Повертає (валідні, невалідні). Невалідний запис має поле _missing зі списком відсутніх полів."""
    valid, invalid = [], []
    for rec in records:
        missing = [f for f in required if rec.get(f) in (None, "")]
        if missing:
            invalid.append({**rec, "_missing": missing})
        else:
            valid.append(rec)
    return valid, invalid


def extract_from_api(url: str = DEFAULT_URL, raw_path: str = "data/api_raw.json",
                     valid_path: str = "data/api_valid.json",
                     required: List[str] = REQUIRED_FIELDS) -> List[Dict]:
    data = fetch_json(url)
    records = data if isinstance(data, list) else [data]
    save_json(records, raw_path)                       # проміжний результат: сирі дані
    valid, invalid = validate(records, required)
    save_json(valid, valid_path)                       # проміжний результат: лише валідні
    print(f"Отримано {len(records)} записів: валідних {len(valid)}, невалідних {len(invalid)}")
    for rec in invalid:
        print(f"  Запис {rec.get('id', '?')}: бракує полів {rec['_missing']}")
    return valid


if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_URL
    extract_from_api(url)
