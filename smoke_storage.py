from storage import load_expenses, save_expenses

if __name__ == '__main__':
    path = 'expenses.json'
    save_expenses(path, [{'id': 1, 'amount': 10, 'category': 'test', 'date': '2026-05-04', 'description': ''}])
    print(load_expenses(path))
