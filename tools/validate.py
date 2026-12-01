# SPDX-FileCopyrightText: 2026 Piantando S.r.l. Societa Benefit and contributors
# SPDX-License-Identifier: EUPL-1.2
"""Validate schemas against the metaschema and every example against its profile.

Schemas are resolved from the local repository, so no network access is needed.
Usage: python tools/validate.py
"""
import json
import pathlib
import sys

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCHEMAS = sorted((ROOT / "schemas").rglob("*.schema.json"))


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    registry = Registry()
    by_profile = {}
    for path in SCHEMAS:
        schema = load(path)
        Draft202012Validator.check_schema(schema)
        registry = registry.with_resource(schema["$id"], Resource.from_contents(schema))
        if path.parent.name == "profiles":
            by_profile[path.name.removesuffix(".schema.json")] = schema
    errors = 0
    for example in sorted((ROOT / "examples").glob("*.json")):
        record = load(example)
        schema = by_profile[record["profile"]]
        validator = Draft202012Validator(schema, registry=registry, format_checker=FormatChecker())
        for error in validator.iter_errors(record):
            errors += 1
            print(f"{example.name}: {error.json_path}: {error.message}")
        print(f"{example.name}: checked against profile {record['profile']}")
    # Records in examples/invalid must be refused: they show what the schema excludes
    for example in sorted((ROOT / "examples" / "invalid").glob("*.json")):
        record = load(example)
        schema = by_profile[record["profile"]]
        validator = Draft202012Validator(schema, registry=registry, format_checker=FormatChecker())
        if next(validator.iter_errors(record), None) is None:
            errors += 1
            print(f"invalid/{example.name}: accepted, but it must be refused")
        else:
            print(f"invalid/{example.name}: refused, as expected")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
