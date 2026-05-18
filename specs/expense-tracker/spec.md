---
title: Personal Expense Tracker CLI
description: Specification for a Python CLI to record and report personal expenses using a JSON file.
author: SpecKit Assistant
ms.date: 2026-05-18
ms.topic: specification
---

# Feature Specification: Personal Expense Tracker CLI

**Feature Branch**: `###-expense-tracker`

**Created**: 2026-05-18

**Status**: Draft

**Input**: User description: "Python CLI expense tracker. Standard library only (json, argparse, datetime, os). No pip. Features: 1) Add expense: amount, category (food/transport/etc), optional description. Auto-date today. 2) Summary: total spending + breakdown by category. 3) List: table format, optional --category filter. Store in expenses.json. Validate: positive amounts, non-empty category. Handle: missing file (auto-create), corrupted file (error), negative amounts (reject)."

## User Scenarios & Testing (mandatory)

### User Story 1 - Add Expense (Priority: P1)

As a user, I want to add a single expense from the command line so that my spending is recorded.

**Why this priority**: Core data capture; without it the app provides no value.

**Independent Test**: Run `python main.py add --amount 12.50 --category food --description "lunch"` and verify `expenses.json` contains a new record with a valid `id`, `amount` (12.5), `category` "food", ISO-8601 `date`, and the provided `description`.

**Acceptance Scenarios**:
1. Given a repository root with no `expenses.json`, when the user adds an expense, then `expenses.json` is created and contains the new expense.
2. Given `expenses.json` exists with valid JSON, when the user adds an expense, then the file is updated with an appended record and preserved existing records.
3. Given the user supplies a non-positive `--amount`, when adding, then the CLI rejects input with a non-zero exit code and a clear error message.
4. Given the user supplies an empty `--category`, when adding, then the CLI rejects input with a non-zero exit code and a clear error message.

---

### User Story 2 - Summary (Priority: P1)

As a user, I want to see total spending and a per-category breakdown so I can understand where money is going.

**Independent Test**: Populate `expenses.json` with multiple records and run `python main.py summary`. Verify output shows total sum and category breakdown numbers that match the dataset.

**Acceptance Scenarios**:
1. Given valid `expenses.json`, when `summary` is run, then it prints total spending and a breakdown by category.
2. Given `expenses.json` is missing, when `summary` is run, then it treats the dataset as empty and reports zero totals (or optionally instructs to add expenses) — implementation MUST document chosen behavior.
3. Given `expenses.json` is corrupted, when `summary` is run, then the program fails fast with a clear error message and non-zero exit code.

---

### User Story 3 - List Expenses (Priority: P2)

As a user, I want to list recorded expenses with optional filtering by category so I can inspect individual entries.

**Independent Test**: With several records in `expenses.json`, run `python main.py list` and verify tabular output contains all records; run `python main.py list --category food` and verify only `food` records appear.

**Acceptance Scenarios**:
1. `python main.py list` shows all expenses in a readable table (id, date, amount, category, description).
2. `python main.py list --category <name>` filters to only that category.
3. If `expenses.json` is missing, `list` behaves consistently with summary (see spec) and documents behavior.

---

### Edge Cases

- What happens when `expenses.json` is corrupted? The program MUST fail fast, printing a clear error message explaining the file is invalid JSON and instructing the user to restore or delete it. No automatic overwrite of corrupted data.
- Concurrent writes are out of scope for this assignment (single-user CLI assumption).
- Very large files are out of scope; the implementation may load the entire JSON into memory.

## Requirements (mandatory)

### Functional Requirements

- **FR-001**: System MUST accept `add` command with flags `--amount`, `--category`, and optional `--description`.
- **FR-002**: System MUST auto-populate `date` with today's date in ISO 8601 format when not supplied.
- **FR-003**: System MUST persist expenses to `expenses.json` as an array of objects.
- **FR-004**: System MUST provide `summary` command that shows total spending and per-category breakdown.
- **FR-005**: System MUST provide `list` command with optional `--category` filter.
- **FR-006**: System MUST validate input at the CLI boundary: `amount` MUST be a positive number, `category` MUST be a non-empty string.
- **FR-007**: If `expenses.json` is missing, storage MUST auto-create it containing an empty JSON array (`[]`).
- **FR-008**: If `expenses.json` contains invalid JSON, the program MUST exit with a non-zero exit code and an informative error message; do not silently truncate or overwrite.

### Key Entities

- **Expense**: {
  - `id`: integer (sequential or generated),
  - `amount`: number (positive),
  - `category`: string,
  - `date`: ISO 8601 string,
  - `description`: string (optional)
}

## Success Criteria (mandatory)

### Measurable Outcomes

- **SC-001**: A manual `add` invocation creates a new expense record in `expenses.json` (verify via file read).
- **SC-002**: `summary` output totals match the sum of `amount` values in `expenses.json` within two decimal places.
- **SC-003**: `list --category X` returns only records whose `category` equals `X`.
- **SC-004**: Invalid JSON in `expenses.json` causes the CLI to fail with a clear error and non-zero exit code.

## Assumptions

- Python 3.9+ is the runtime.
- Allowed modules: `json`, `argparse`, `datetime`, `os` (no third-party packages).
- Single-user CLI; no concurrent access handling required.
- `expenses.json` resides in repository root unless overridden by an optional `--file` flag (implementation may add this as an enhancement but must default to repository root).

## Manual Test Checklist (to include in tasks)

- Storage layer: create and read an `expenses.json` file using `storage.load_expenses()` and `storage.save_expenses()` helper functions.
- Add command: verify CLI rejects negative amounts and empty categories.
- Summary: verify totals and breakdown match dataset.
- List: verify table formatting and category filtering.
- Corruption handling: write invalid JSON to `expenses.json` and verify CLI fails with a helpful message.

## Acceptance Test Commands

```bash
# Storage layer:
python -c "from storage import load_expenses, save_expenses; save_expenses([{'id':1,'amount':10,'category':'test','date':'2026-05-04','description':''}]); print(load_expenses())"

# Add expenses:
python main.py add --amount 50 --category food --description "lunch"
python main.py add --amount 3.50 --category transport
python main.py add --amount 15 --category entertainment --description "movie"

# Validation (should error):
python main.py add --amount -5 --category food

# Summary:
python main.py summary

# List:
python main.py list
python main.py list --category food

# Corruption handling:
echo not json > expenses.json
python main.py summary
```

## Notes

- Keep implementations minimal and focused on testability and clarity.
- Follow the project constitution: spec-first, standard-library only, simplicity, incremental delivery, and manual testing checkpoints.
