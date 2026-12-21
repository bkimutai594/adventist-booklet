#!/usr/bin/env python3
import json
from pathlib import Path

from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = ROOT / "content" / "schemas"
DATA_DIR = ROOT / "content" / "sample-data"


def main() -> int:
    failures = []

    for schema_path in sorted(SCHEMA_DIR.glob("*.schema.json")):
        content_type = schema_path.name.removesuffix(".schema.json")
        data_path = DATA_DIR / f"{content_type}.json"

        if not data_path.exists():
            continue

        with schema_path.open("r", encoding="utf-8") as schema_file:
            schema = json.load(schema_file)
        with data_path.open("r", encoding="utf-8") as data_file:
            data = json.load(data_file)

        validator = Draft202012Validator(schema)
        for error in sorted(validator.iter_errors(data), key=lambda item: list(item.path)):
            location = ".".join(str(part) for part in error.absolute_path)
            failures.append(f"{data_path.relative_to(ROOT)}: {location}: {error.message}")

    if failures:
        print("Content validation failed:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("Content validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
