---
description: "Task list for Personal Expense Tracker feature"
---

# Tasks: Personal Expense Tracker

**Input**: `specs/expense-tracker/spec.md`, `specs/expense-tracker/plan.md`

## Phase 1: Setup (P1 - parallel)

- [ ] T001 Setup project skeleton: create `main.py`, `logic.py`, `storage.py`, `README.md` in repository root.
- [ ] T002 Add `specs/expense-tracker/spec.md` and `specs/expense-tracker/plan.md` (already present).
- [ ] T003 Create `specs/expense-tracker/tasks.md` (this file).

## Phase 2: Storage Layer (Blocking)

- [ ] T010 Implement `storage.load_expenses(file_path: str) -> list` in `storage.py`.
  - Behavior: if `file_path` missing → create file containing `[]` and return `[]`.
  - If file contains invalid JSON → raise `ValueError` with a clear message (do not overwrite).
- [ ] T011 Implement `storage.save_expenses(file_path: str, expenses: list) -> None` in `storage.py`.
  - Ensure atomic-ish write (write to temp file then replace) if practical within stdlib constraints.
- [ ] T012 Add manual smoke script `smoke_storage.py` to exercise load/save.
- [ ] T013 Manual test: run storage smoke script and verify `expenses.json` is created and readable.

## Phase 3: Logic Layer

- [ ] T020 Implement `logic.add_expense(expenses: list, amount: float, category: str, description: str) -> dict` in `logic.py`.
  - Assign sequential integer `id` (max existing id + 1, or 1 if none).
  - Add ISO-8601 `date` when not supplied (use `datetime.date.today().isoformat()`).
  - Return the new expense dict.
- [ ] T021 Implement `logic.summary(expenses: list) -> dict` returning `{ 'total': float, 'by_category': {category: total, ...} }`.
- [ ] T022 Implement `logic.list_expenses(expenses: list, category: str|None) -> list` to optionally filter by category.
- [ ] T023 Manual test: call logic functions with sample data to verify correctness.

## Phase 4: CLI + Validation (Blocking before delivery)

- [ ] T030 Implement `main.py` CLI using `argparse` exposing commands:
  - `add --amount <float> --category <str> [--description <str>]`
  - `summary`
  - `list [--category <str>]`
- [ ] T031 Validate input at CLI boundary in `main.py`:
  - `amount` MUST be positive (> 0). Reject with non-zero exit code otherwise.
  - `category` MUST be non-empty. Reject with non-zero exit code otherwise.
- [ ] T032 Wire CLI to `storage` and `logic` modules: load expenses, perform operation, save if modified.
- [ ] T033 Manual test: perform end-to-end manual tests (`add`, `summary`, `list`) following spec checklist.

## Phase 5: Documentation & Delivery

- [ ] T040 Add short `README.md` run instructions with manual test commands.
- [ ] T041 Add `smoke_storage.py` usage notes to README.
- [ ] T042 Final manual verification: corruption handling (write invalid JSON and verify CLI fails as specified).
- [ ] T043 Commit changes in small increments per constitution.

## Acceptance Tests (manual checkpoints)

- [ ] AT001 Storage: `python -c "from storage import load_expenses, save_expenses; save_expenses([{'id':1,'amount':10,'category':'test','date':'2026-05-04','description':''}]); print(load_expenses())"`
- [ ] AT002 Add command: `python main.py add --amount 50 --category food --description "lunch"`
- [ ] AT003 Validation rejection: `python main.py add --amount -5 --category food` (should error)
- [ ] AT004 Summary: `python main.py summary`
- [ ] AT005 List and filter: `python main.py list` and `python main.py list --category food`
- [ ] AT006 Corruption handling: `echo not json > expenses.json` then `python main.py summary` (should error)


---

Notes:
- Keep tasks small and commit after each task or logical group.
- Manual testing is REQUIRED before marking tasks complete (per constitution).
