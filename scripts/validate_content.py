#!/usr/bin/env python3
import json
import re
from datetime import date, timedelta
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = ROOT / "content" / "schemas"
DATA_DIR = ROOT / "content" / "sample-data"
LESSON_ASSET_DIR = ROOT / "app" / "assets" / "lessons"
HYMN_CATALOG = ROOT / "app" / "assets" / "hymns" / "catalog.json"
DEVOTIONAL_YEAR = ROOT / "app" / "assets" / "devotionals" / "2027.json"
SERMON_YEAR = ROOT / "app" / "assets" / "sermons" / "2027.json"
PRAYER_GUIDE = ROOT / "app" / "assets" / "prayers" / "ten-day.json"
READING_REFERENCE = re.compile(
    r"^(?P<book>.+?)\s+(?P<chapter>\d+):(?P<first>\d+)-(?P<last>\d+)$"
)


def validate_file(schema_path: Path, data_path: Path, failures: list[str]) -> dict:
    with schema_path.open("r", encoding="utf-8") as schema_file:
        schema = json.load(schema_file)
    with data_path.open("r", encoding="utf-8") as data_file:
        data = json.load(data_file)

    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    for error in sorted(validator.iter_errors(data), key=lambda item: list(item.path)):
        location = ".".join(str(part) for part in error.absolute_path)
        failures.append(f"{data_path.relative_to(ROOT)}: {location}: {error.message}")
    return data


def validate_quarter_dates(data_path: Path, data: dict, failures: list[str]) -> None:
    weeks = data.get("reading_schedule")
    if not isinstance(weeks, list):
        return

    previous_date = None
    for index, week in enumerate(weeks, start=1):
        if not isinstance(week, dict):
            continue
        if week.get("week") != index:
            failures.append(
                f"{data_path.relative_to(ROOT)}: reading_schedule.{index - 1}.week: "
                f"expected {index}"
            )
        try:
            current_date = date.fromisoformat(week.get("date", ""))
        except (TypeError, ValueError):
            continue
        if previous_date and current_date != previous_date + timedelta(days=7):
            failures.append(
                f"{data_path.relative_to(ROOT)}: reading_schedule.{index - 1}.date: "
                "weekly dates must be seven days apart"
            )
        previous_date = current_date


def validate_devotional_dates(data_path: Path, data: dict, failures: list[str]) -> None:
    days = data.get("days")
    if not isinstance(days, list):
        return
    expected_count = 366 if _is_leap_year(data.get("year")) else 365
    if len(days) != expected_count:
        failures.append(
            f"{data_path.relative_to(ROOT)}: days: expected {expected_count}, got {len(days)}"
        )
    try:
        expected_date = date(int(data["year"]), 1, 1)
    except (KeyError, TypeError, ValueError):
        return
    for index, day in enumerate(days):
        if not isinstance(day, dict):
            continue
        try:
            current_date = date.fromisoformat(day.get("date", ""))
        except (TypeError, ValueError):
            continue
        if current_date != expected_date + timedelta(days=index):
            failures.append(
                f"{data_path.relative_to(ROOT)}: days.{index}.date: "
                "dates must be consecutive and within the devotional year"
            )


def validate_sermon_dates(data_path: Path, data: dict, failures: list[str]) -> None:
    sermons = data.get("sermons")
    if not isinstance(sermons, list):
        return
    if len(sermons) != 52:
        failures.append(
            f"{data_path.relative_to(ROOT)}: sermons: expected 52, got {len(sermons)}"
        )
    try:
        first_sabbath = date(int(data["year"]), 1, 1)
    except (KeyError, TypeError, ValueError):
        return
    first_sabbath += timedelta(days=(5 - first_sabbath.weekday()) % 7)
    for index, sermon in enumerate(sermons):
        if not isinstance(sermon, dict):
            continue
        try:
            current_date = date.fromisoformat(sermon.get("date", ""))
        except (TypeError, ValueError):
            continue
        if current_date != first_sabbath + timedelta(days=index * 7):
            failures.append(
                f"{data_path.relative_to(ROOT)}: sermons.{index}.date: "
                "sermon dates must be weekly Sabbaths"
            )


def validate_prayer_readings(
    data_path: Path, data: dict, failures: list[str]
) -> None:
    days = data.get("days")
    if not isinstance(days, list):
        return
    for language in ("en", "sw"):
        bible_path = ROOT / "app" / "assets" / "bibles" / f"{language}.json"
        if not bible_path.exists():
            continue
        with bible_path.open("r", encoding="utf-8") as bible_file:
            bible = json.load(bible_file)
        books = {
            book["id"]: book
            for book in bible.get("books", [])
            if isinstance(book, dict) and isinstance(book.get("id"), str)
        }
        for index, day in enumerate(days):
            if not isinstance(day, dict) or not isinstance(day.get("reading"), dict):
                continue
            reading = day["reading"]
            location = f"{data_path.relative_to(ROOT)}: days.{index}.reading"
            book = books.get(reading.get("book_id"))
            if book is None:
                failures.append(
                    f"{location}: unknown {language} book {reading.get('book_id')!r}"
                )
                continue
            chapters = book.get("chapters", [])
            chapter_number = reading.get("chapter")
            if (
                not isinstance(chapter_number, int)
                or chapter_number < 1
                or chapter_number > len(chapters)
            ):
                failures.append(
                    f"{location}: invalid chapter {chapter_number!r} in {book['name']}"
                )
                continue
            chapter = chapters[chapter_number - 1]
            verse_numbers = {
                verse.get("number")
                for verse in chapter.get("verses", [])
                if isinstance(verse, dict)
            }
            first = reading.get("start_verse")
            last = reading.get("end_verse")
            if (
                not isinstance(first, int)
                or not isinstance(last, int)
                or first > last
                or any(number not in verse_numbers for number in range(first, last + 1))
            ):
                failures.append(
                    f"{location}: invalid {language} verse range "
                    f"{first!r}-{last!r} in {book['name']} {chapter_number}"
                )


def _is_leap_year(year: object) -> bool:
    if not isinstance(year, int):
        return False
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def validate_reading_references(
    data_path: Path, data: dict, failures: list[str]
) -> None:
    for language in ("en", "sw"):
        bible_path = ROOT / "app" / "assets" / "bibles" / f"{language}.json"
        if not bible_path.exists():
            continue
        with bible_path.open("r", encoding="utf-8") as bible_file:
            bible = json.load(bible_file)
        books = {
            book["name"].casefold(): book
            for book in bible.get("books", [])
            if isinstance(book, dict) and isinstance(book.get("name"), str)
        }

        if isinstance(data.get("days"), list):
            reading_groups = [
                (index, day.get("reading", {}))
                for index, day in enumerate(data["days"])
                if isinstance(day, dict)
            ]
        elif isinstance(data.get("sermons"), list):
            reading_groups = [
                (index, sermon.get("readings", {}))
                for index, sermon in enumerate(data["sermons"])
                if isinstance(sermon, dict)
            ]
        else:
            reading_groups = [
                (index, week.get("readings", {}))
                for index, week in enumerate(data.get("reading_schedule", []))
                if isinstance(week, dict)
            ]

        for reading_index, localized_readings in reading_groups:
            if not isinstance(localized_readings, dict):
                continue
            readings = localized_readings.get(language, [])
            if isinstance(readings, str):
                readings = [readings]
            if not isinstance(readings, list):
                continue
            for reading in readings:
                if not isinstance(reading, str):
                    continue
                match = READING_REFERENCE.fullmatch(reading)
                location = (
                    f"{data_path.relative_to(ROOT)}: "
                    f"readings.{reading_index}.{language}"
                )
                if match is None:
                    failures.append(f"{location}: invalid reading reference {reading!r}")
                    continue
                book = books.get(match.group("book").casefold())
                if book is None:
                    failures.append(
                        f"{location}: unknown {language} book {match.group('book')!r}"
                    )
                    continue
                chapter_number = int(match.group("chapter"))
                chapters = book.get("chapters", [])
                if chapter_number < 1 or chapter_number > len(chapters):
                    failures.append(
                        f"{location}: chapter {chapter_number} is not in {book['name']}"
                    )
                    continue
                verses = {
                    verse.get("number")
                    for verse in chapters[chapter_number - 1].get("verses", [])
                }
                first = int(match.group("first"))
                last = int(match.group("last"))
                if first > last or not all(
                    verse_number in verses for verse_number in range(first, last + 1)
                ):
                    failures.append(
                        f"{location}: verses {first}-{last} are not in "
                        f"{book['name']} {chapter_number}"
                    )


def main() -> int:
    failures = []

    for schema_path in sorted(SCHEMA_DIR.glob("*.schema.json")):
        content_type = schema_path.name.removesuffix(".schema.json")
        data_path = DATA_DIR / f"{content_type}.json"

        if not data_path.exists():
            continue

        validate_file(schema_path, data_path, failures)

    quarter_schema = SCHEMA_DIR / "quarterly.schema.json"
    for data_path in sorted(LESSON_ASSET_DIR.glob("*.json")):
        data = validate_file(quarter_schema, data_path, failures)
        if isinstance(data, dict):
            validate_quarter_dates(data_path, data, failures)
            validate_reading_references(data_path, data, failures)

    if HYMN_CATALOG.exists():
        validate_file(
            SCHEMA_DIR / "hymn-catalog.schema.json", HYMN_CATALOG, failures
        )

    if DEVOTIONAL_YEAR.exists():
        devotional = validate_file(
            SCHEMA_DIR / "daily-devotional.schema.json",
            DEVOTIONAL_YEAR,
            failures,
        )
        if isinstance(devotional, dict):
            validate_devotional_dates(DEVOTIONAL_YEAR, devotional, failures)
            validate_reading_references(DEVOTIONAL_YEAR, devotional, failures)

    if SERMON_YEAR.exists():
        sermons = validate_file(
            SCHEMA_DIR / "sermon-year.schema.json",
            SERMON_YEAR,
            failures,
        )
        if isinstance(sermons, dict):
            validate_sermon_dates(SERMON_YEAR, sermons, failures)
            validate_reading_references(SERMON_YEAR, sermons, failures)

    if PRAYER_GUIDE.exists():
        validate_file(
            SCHEMA_DIR / "prayers.schema.json",
            PRAYER_GUIDE,
            failures,
        )
        with PRAYER_GUIDE.open("r", encoding="utf-8") as prayer_file:
            prayers = json.load(prayer_file)
        if isinstance(prayers, dict):
            validate_prayer_readings(PRAYER_GUIDE, prayers, failures)

    if failures:
        print("Content validation failed:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("Content validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
