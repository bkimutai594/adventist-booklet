#!/usr/bin/env python3
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    failures = []
    for path in sorted(ROOT.rglob("*.json")):
        if ".git" in path.parts:
            continue
        try:
            with path.open("r", encoding="utf-8") as file:
                json.load(file)
        except json.JSONDecodeError as error:
            failures.append(f"{path.relative_to(ROOT)}: {error}")

    if failures:
        print("JSON formatting checks failed:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("JSON formatting check passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
