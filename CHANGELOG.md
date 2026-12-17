# Changelog

This project follows additive spec versioning: backward-compatible additions bump the minor version; breaking changes bump the major version.

## [1.1.0] — 2026-12-17

Adds a role-based pay lookup so HTOKEN labor can be priced in money from a job role.

- New spec document: `HTOKEN-SPEC-v1.1.md` (v1.0.0 retained as `HTOKEN-SPEC-v1.0.md`).
- Section 20: role registry fields (`role_id`, `display_name`, `pay_unit`, `currency`, `average_pay`, `source_ref`, `as_of`), conversion `htoken_cost = htoken_hours × resolved_hourly_rate` using the existing hours definition in Section 5.1, and override precedence (contract → internal → market → published reference → custom EXAMPLE).
- Ledger fields: `htoken_role_id`, `htoken_rate_source`, `htoken_rate_as_of`, `htoken_rate_source_ref`.
- API: `GET /htoken/roles`, `GET /htoken/roles/{role_id}`.
- JSON Schema and a **REFERENCE** U.S. BLS OEWS May 2025 national mean hourly wage table (not billing rates).
- Conversion examples and `tests/validate_role_pay_registry.py`.

## [1.0.0] — 2026-03-14

Initial draft of the HTOKEN Standard Specification (19 sections).
