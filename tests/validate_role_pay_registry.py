#!/usr/bin/env python3
"""Validate the HTOKEN 1.1 role-pay registry, schema, and conversion examples.

Uses the Python standard library only (no jsonschema package required).
Run from the repository root:

    python3 tests/validate_role_pay_registry.py
"""

from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schema" / "htoken-role-pay-registry.schema.json"
REGISTRY_PATH = ROOT / "examples" / "role-pay-registry.us-bls-oews-may-2025.json"
CONVERSION_PATH = ROOT / "examples" / "htoken-to-pay.example.json"
SPEC_PATH = ROOT / "HTOKEN-SPEC-v1.1.md"

ROLE_ID_RE = re.compile(r"^[a-z][a-z0-9_]*$")
SOC_RE = re.compile(r"^[0-9]{2}-[0-9]{4}$")
AS_OF_RE = re.compile(r"^[0-9]{4}-[0-9]{2}(-[0-9]{2})?$")
CURRENCY_RE = re.compile(r"^[A-Z]{3}$")

# Mean hourly wages transcribed from BLS OEWS May 2025 Table 1
# https://www.bls.gov/news.release/ocwage.t01.htm
EXPECTED_BLS_MEAN_HOURLY = {
    "developer": 71.20,
    "web_developer": 47.49,
    "programmer": 50.56,
    "qa_tester": 53.60,
    "designer": 33.92,
    "ui_designer": 56.49,
    "analyst": 54.71,
    "data_scientist": 60.96,
    "computer_systems_analyst": 55.10,
    "operations_research_analyst": 47.95,
    "financial_analyst": 56.15,
    "lawyer": 89.35,
    "paralegal": 33.51,
    "accountant": 45.56,
    "project_manager": 53.24,
    "hr_specialist": 39.42,
    "market_research_analyst": 43.03,
    "compliance_officer": 42.50,
    "information_security_analyst": 63.71,
    "network_administrator": 49.85,
    "technical_writer": 46.62,
    "customer_service": 22.40,
    "it_support": 32.37,
    "medical_records_specialist": 27.30,
    "registered_nurse": 48.76,
    "public_relations_specialist": 40.44,
    "executive_assistant": 38.05,
    "bookkeeping_clerk": 25.75,
    "sales_representative_services": 39.63,
    "general_operations_manager": 64.87,
}

REQUIRED_ROLE_FIELDS = (
    "role_id",
    "display_name",
    "pay_unit",
    "currency",
    "average_pay",
    "source_ref",
    "as_of",
)

errors: list[str] = []


def fail(msg: str) -> None:
    errors.append(msg)


def load_json(path: Path) -> object:
    if not path.is_file():
        fail(f"missing file: {path.relative_to(ROOT)}")
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"invalid JSON in {path.relative_to(ROOT)}: {exc}")
        return None


def source_ref_ok(value: object) -> bool:
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, dict):
        citation = value.get("citation")
        return isinstance(citation, str) and bool(citation.strip())
    return False


def validate_schema_file(schema: object) -> None:
    if not isinstance(schema, dict):
        return
    required = schema.get("required")
    defs = schema.get("$defs") or schema.get("definitions") or {}
    role = defs.get("roleEntry") if isinstance(defs, dict) else None
    if not isinstance(required, list) or "roles" not in required:
        fail("schema must require a top-level roles array")
    if not isinstance(role, dict):
        fail("schema must define $defs.roleEntry")
        return
    role_required = role.get("required")
    if not isinstance(role_required, list):
        fail("schema roleEntry.required missing")
        return
    for field in REQUIRED_ROLE_FIELDS:
        if field not in role_required:
            fail(f"schema roleEntry must require {field}")


def validate_registry(registry: object) -> dict[str, dict]:
    if not isinstance(registry, dict):
        return {}
    for field in (
        "registry_id",
        "spec_version",
        "status",
        "pay_unit",
        "currency",
        "as_of",
        "source_ref",
        "roles",
    ):
        if field not in registry:
            fail(f"registry missing {field}")
    if registry.get("status") != "REFERENCE":
        fail("BLS example registry status must be REFERENCE (not EXAMPLE)")
    if registry.get("pay_unit") != "hourly":
        fail("registry pay_unit must be hourly")
    if registry.get("currency") != "USD":
        fail("BLS registry currency must be USD")
    if registry.get("as_of") != "2025-05":
        fail("BLS registry as_of must be 2025-05")
    if not source_ref_ok(registry.get("source_ref")):
        fail("registry source_ref is missing or empty")

    roles = registry.get("roles")
    if not isinstance(roles, list) or not roles:
        fail("registry.roles must be a non-empty array")
        return {}

    by_id: dict[str, dict] = {}
    for i, role in enumerate(roles):
        prefix = f"roles[{i}]"
        if not isinstance(role, dict):
            fail(f"{prefix} is not an object")
            continue
        for field in REQUIRED_ROLE_FIELDS:
            if field not in role:
                fail(f"{prefix} missing {field}")
        role_id = role.get("role_id")
        if not isinstance(role_id, str) or not ROLE_ID_RE.match(role_id):
            fail(f"{prefix}.role_id is invalid: {role_id!r}")
        elif role_id in by_id:
            fail(f"duplicate role_id: {role_id}")
        else:
            by_id[role_id] = role
        if role.get("pay_unit") != "hourly":
            fail(f"{prefix} pay_unit must be hourly")
        if not isinstance(role.get("currency"), str) or not CURRENCY_RE.match(
            role["currency"]
        ):
            fail(f"{prefix} currency must be ISO 4217")
        if not isinstance(role.get("as_of"), str) or not AS_OF_RE.match(role["as_of"]):
            fail(f"{prefix} as_of must be YYYY-MM or YYYY-MM-DD")
        if not source_ref_ok(role.get("source_ref")):
            fail(f"{prefix} source_ref is missing or empty")
        pay = role.get("average_pay")
        if not isinstance(pay, (int, float)) or isinstance(pay, bool) or pay <= 0:
            fail(f"{prefix} average_pay must be a positive number")
        soc = role.get("soc_code")
        if soc is not None and (not isinstance(soc, str) or not SOC_RE.match(soc)):
            fail(f"{prefix} soc_code must match ##-####")
        if role.get("value_kind") != "REFERENCE":
            fail(f"{prefix} value_kind must be REFERENCE for the BLS registry")

    for role_id, expected in EXPECTED_BLS_MEAN_HOURLY.items():
        role = by_id.get(role_id)
        if role is None:
            fail(f"BLS registry missing expected role_id {role_id}")
            continue
        actual = role.get("average_pay")
        if not isinstance(actual, (int, float)) or abs(actual - expected) > 0.001:
            fail(
                f"{role_id} average_pay is {actual!r}, expected BLS mean hourly {expected}"
            )

    extra = set(by_id) - set(EXPECTED_BLS_MEAN_HOURLY)
    if extra:
        fail(f"unexpected role_id values in BLS registry: {sorted(extra)}")

    return by_id


def almost_equal(a: float, b: float) -> bool:
    return math.isclose(a, b, rel_tol=0, abs_tol=0.005)


def validate_conversion(doc: object, roles: dict[str, dict]) -> None:
    if not isinstance(doc, dict):
        return
    cases = doc.get("cases")
    if not isinstance(cases, list) or not cases:
        fail("conversion example must include a non-empty cases array")
        return
    for i, case in enumerate(cases):
        prefix = f"cases[{i}]"
        if not isinstance(case, dict):
            fail(f"{prefix} is not an object")
            continue
        hours = case.get("htoken_hours")
        rate = case.get("resolved_hourly_rate")
        cost = case.get("htoken_cost")
        role_id = case.get("htoken_role_id")
        if not isinstance(hours, (int, float)) or not isinstance(rate, (int, float)):
            fail(f"{prefix} missing numeric htoken_hours or resolved_hourly_rate")
            continue
        if not isinstance(cost, (int, float)):
            fail(f"{prefix} missing numeric htoken_cost")
            continue
        expected = hours * rate
        if not almost_equal(float(cost), float(expected)):
            fail(f"{prefix} htoken_cost {cost} != {hours} × {rate} (= {expected})")
        source = case.get("htoken_rate_source")
        if source == "published_reference" and role_id in roles:
            published = roles[role_id]["average_pay"]
            if not almost_equal(float(rate), float(published)):
                fail(
                    f"{prefix} published_reference rate {rate} does not match registry {published}"
                )
        if source == "contract":
            published = case.get("published_reference_rate")
            if published is not None and almost_equal(float(rate), float(published)):
                fail(f"{prefix} contract override did not differ from published rate")


def validate_spec_mentions() -> None:
    if not SPEC_PATH.is_file():
        fail("HTOKEN-SPEC-v1.1.md is missing")
        return
    text = SPEC_PATH.read_text(encoding="utf-8")
    for needle in (
        "## 20. Role-Based Pay Lookup",
        "human_effort_hours = htoken_hours",
        "71.20",
        "published_reference",
        "source_ref",
    ):
        if needle not in text:
            fail(f"spec v1.1 missing expected text: {needle}")


def main() -> int:
    schema = load_json(SCHEMA_PATH)
    registry = load_json(REGISTRY_PATH)
    conversion = load_json(CONVERSION_PATH)
    if schema is not None:
        validate_schema_file(schema)
    roles = validate_registry(registry) if registry is not None else {}
    if conversion is not None:
        validate_conversion(conversion, roles)
    validate_spec_mentions()
    if errors:
        print("FAIL")
        for err in errors:
            print(f"  - {err}")
        return 1
    print("OK")
    print(f"  schema:    {SCHEMA_PATH.relative_to(ROOT)}")
    print(f"  registry:  {REGISTRY_PATH.relative_to(ROOT)} ({len(roles)} roles)")
    print(f"  conversion:{CONVERSION_PATH.relative_to(ROOT)}")
    print(f"  spec:      {SPEC_PATH.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
