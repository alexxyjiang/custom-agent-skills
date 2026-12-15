#!/usr/bin/env python3
"""Validate sample contracts with the mature jsonschema library when already installed."""
import json
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

base = Path(__file__).resolve().parents[1]
for path in (base / "assets").glob("*.contract.json"):
    contract = json.loads(path.read_text())
    for direction in ("input", "output"):
        schema = contract[direction + "Schema"]
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        for example in contract["examples"]:
            validator.validate(example[direction])
    print(f"Validated {path.name}")
