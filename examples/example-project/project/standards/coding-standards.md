---
title: Coding standards — nightowl
created: 2026-10-24
type: standards
status: fresh
mission_link: Keep the codebase boring, reviewable, and one-person maintainable
---

# Coding standards — nightowl

## Rules
- Python 3.11+, stdlib first; third-party deps need a DR.
- `ruff` clean (`ruff check`, `ruff format`) — machine-checked.
- Type hints on public functions; tests at the CLI seam only.

## Machine-checked
| Rule | Tool |
|------|------|
| lint + format | `ruff check . && ruff format --check .` |
| tests | `python -m pytest` |
