import json
import os
import datetime

DEFAULT_FILE = "expenses.json"


def load_expenses(file_path: str = DEFAULT_FILE) -> list:
    if not os.path.exists(file_path):
        # auto-create an empty JSON array
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump([], f)
        return []
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON in {file_path}: {e}") from e


def save_expenses(file_path: str, expenses: list) -> None:
    temp_path = file_path + ".tmp"
    with open(temp_path, "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=2)
    # atomic replace
    os.replace(temp_path, file_path)
