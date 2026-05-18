<!--
Sync Impact Report:
Version change: UNSET -> 1.0.0
Modified principles:
- [PRINCIPLE_1_NAME] -> Spec-First
- [PRINCIPLE_2_NAME] -> Standard Library Only
- [PRINCIPLE_3_NAME] -> Simplicity
- [PRINCIPLE_4_NAME] -> Incremental Delivery
- [PRINCIPLE_5_NAME] -> Manual Testing Required
Added principles:
- Data Persistence (expenses.json behavior)
- Validation (CLI boundary)
Removed sections: None
Templates requiring updates:
- .specify/templates/spec-template.md: ⚠ pending (add explicit standard-library-only constraint)
- .specify/templates/plan-template.md: ⚠ pending (include constitution gates & allowed modules)
- .specify/templates/tasks-template.md: ⚠ pending (make manual testing checkpoints required)
Follow-up TODOs:
- TODO(RATIFICATION_DATE): set the ratification date when this constitution is ratified.
-->

# Personal Expense Tracker Constitution

## Core Principles

### Spec-First
All work for this assignment MUST begin with a written specification (`spec.md`). Specs must include prioritized user stories, acceptance criteria, and independent test descriptions. No implementation begins without an approved spec.

### Standard Library Only
Implementations MUST use only the Python Standard Library. Explicitly allowed modules for this project are: `json`, `argparse`, `datetime`, and `os`. Use of third-party packages or `pip` installations is prohibited.

### Simplicity
Prefer plain functions and dictionaries for data structures and behavior. Avoid classes unless a clear, justified need for object orientation exists (rare for this assignment).

### Incremental Delivery
Deliver work in small, demonstrable increments. Each increment MUST be independently testable and provide a usable improvement over the previous state.

### Manual Testing Required
Every increment MUST include manual testing checkpoints described in the spec and plan. A human must verify the manual tests pass before marking an increment complete.

### Data Persistence (expenses.json)
Use a single JSON file named `expenses.json` as the authoritative data store. Behavior requirements:
- If `expenses.json` is missing, the storage layer MUST auto-create a valid, empty JSON array file.
- If `expenses.json` contains invalid JSON (corrupted), the program MUST fail fast with a clear error message and avoid silent data loss.
- Expense records SHOULD include: `id` (integer), `amount` (number), `category` (string), `date` (ISO 8601 string), `description` (string, optional).

### Validation at the CLI boundary
All input validation MUST occur at the CLI boundary (`main.py`). Reject invalid input early (for example: non-positive `--amount`, empty `--category`, improperly formatted dates). Validation errors MUST produce non-zero exit codes and human-readable error messages.

## Constraints

Technology constraints for this assignment:
- Language: Python 3.9+.
- Allowed modules: `json`, `argparse`, `datetime`, `os` only. No external dependencies.
- Data storage: `expenses.json` in repository root (auto-created if missing).

## Development Workflow

- Project layout recommendation: `main.py` (CLI & validation) → `logic.py` (business logic) → `storage.py` (JSON read/write).
- Follow the spec → plan → tasks → implement flow. Stop at manual-test checkpoints for human verification.
- Commit frequently and keep each commit small and focused to a single increment.

## Governance

Amendments to this constitution MUST be made via a documented pull request describing the change, rationale, and any migration steps. Amendments require review and approval by the project owner or instructor.

Versioning policy:
- Initial adoption for assignment: `1.0.0`.
- Follow semantic versioning for constitution changes: MAJOR for incompatible governance changes, MINOR for added principles/sections, PATCH for wording/typo fixes.

**Version**: 1.0.0 | **Ratified**: TODO(RATIFICATION_DATE): set when ratified | **Last Amended**: 2026-05-18
