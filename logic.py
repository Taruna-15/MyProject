import datetime


def add_expense(expenses: list, amount: float, category: str, description: str = "") -> dict:
    # assign integer id
    max_id = 0
    for e in expenses:
        try:
            if int(e.get("id", 0)) > max_id:
                max_id = int(e.get("id", 0))
        except Exception:
            continue
    new_id = max_id + 1
    expense = {
        "id": new_id,
        "amount": float(amount),
        "category": category,
        "date": datetime.date.today().isoformat(),
        "description": description or "",
    }
    expenses.append(expense)
    return expense


def summary(expenses: list) -> dict:
    total = 0.0
    by_category = {}
    for e in expenses:
        try:
            amt = float(e.get("amount", 0))
        except Exception:
            amt = 0.0
        total += amt
        cat = e.get("category", "")
        by_category[cat] = by_category.get(cat, 0.0) + amt
    # round to 2 decimals for presentation
    return {"total": round(total, 2), "by_category": {k: round(v, 2) for k, v in by_category.items()}}


def list_expenses(expenses: list, category: str | None = None) -> list:
    if category:
        return [e for e in expenses if e.get("category") == category]
    return list(expenses)
