import argparse
import json
import os
import datetime

from storage import load_expenses, save_expenses
from logic import add_expense, summary, list_expenses

DEFAULT_FILE = "expenses.json"


def error(msg: str, code: int = 1):
    print(msg, file=os.sys.stderr)
    raise SystemExit(code)


def cmd_add(args):
    # validate at CLI boundary
    try:
        amount = float(args.amount)
    except Exception:
        error("Invalid amount; must be a number.")
    if amount <= 0:
        error("Amount must be positive.")
    category = args.category.strip() if args.category else ""
    if not category:
        error("Category must be a non-empty string.")

    file_path = args.file or DEFAULT_FILE
    try:
        expenses = load_expenses(file_path)
    except ValueError as e:
        error(str(e))

    new = add_expense(expenses, amount, category, args.description or "")
    save_expenses(file_path, expenses)
    print(f"Added expense {new['id']}: {new['amount']} {new['category']} on {new['date']}")


def cmd_summary(args):
    file_path = args.file or DEFAULT_FILE
    try:
        expenses = load_expenses(file_path)
    except ValueError as e:
        error(str(e))
    s = summary(expenses)
    print(f"Total: {s['total']}")
    print("Breakdown by category:")
    for cat, amt in s["by_category"].items():
        print(f"- {cat}: {amt}")


def cmd_list(args):
    file_path = args.file or DEFAULT_FILE
    try:
        expenses = load_expenses(file_path)
    except ValueError as e:
        error(str(e))
    rows = list_expenses(expenses, args.category)
    # simple table
    print(f"{'ID':>3}  {'DATE':10}  {'AMOUNT':>8}  {'CATEGORY':10}  DESCRIPTION")
    for e in rows:
        print(f"{e.get('id', ''):>3}  {e.get('date',''):10}  {e.get('amount',''):8}  {e.get('category',''):10}  {e.get('description','')}")


def main():
    parser = argparse.ArgumentParser(prog="expense-tracker")
    parser.add_argument("--file", help="Path to expenses.json (defaults to expenses.json in cwd)")
    sub = parser.add_subparsers(dest="cmd")

    p_add = sub.add_parser("add", help="Add a new expense")
    p_add.add_argument("--amount", required=True, help="Amount (positive number)")
    p_add.add_argument("--category", required=True, help="Category name")
    p_add.add_argument("--description", required=False, help="Optional description")
    p_add.set_defaults(func=cmd_add)

    p_summary = sub.add_parser("summary", help="Show spending summary")
    p_summary.set_defaults(func=cmd_summary)

    p_list = sub.add_parser("list", help="List expenses")
    p_list.add_argument("--category", required=False, help="Filter by category")
    p_list.set_defaults(func=cmd_list)

    args = parser.parse_args()
    if not hasattr(args, "func"):
        parser.print_help()
        return
    args.func(args)


if __name__ == "__main__":
    main()
