#!/usr/bin/env python3
"""Download pinned Bible editions, validate their canon, and build app assets."""

import hashlib
import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "app" / "assets" / "bibles"

BOOKS = [
    ("GEN", "Genesis", 50),
    ("EXO", "Exodus", 40),
    ("LEV", "Leviticus", 27),
    ("NUM", "Numbers", 36),
    ("DEU", "Deuteronomy", 34),
    ("JOS", "Joshua", 24),
    ("JDG", "Judges", 21),
    ("RUT", "Ruth", 4),
    ("1SA", "1 Samuel", 31),
    ("2SA", "2 Samuel", 24),
    ("1KI", "1 Kings", 22),
    ("2KI", "2 Kings", 25),
    ("1CH", "1 Chronicles", 29),
    ("2CH", "2 Chronicles", 36),
    ("EZR", "Ezra", 10),
    ("NEH", "Nehemiah", 13),
    ("EST", "Esther", 10),
    ("JOB", "Job", 42),
    ("PSA", "Psalms", 150),
    ("PRO", "Proverbs", 31),
    ("ECC", "Ecclesiastes", 12),
    ("SNG", "Song of Solomon", 8),
    ("ISA", "Isaiah", 66),
    ("JER", "Jeremiah", 52),
    ("LAM", "Lamentations", 5),
    ("EZK", "Ezekiel", 48),
    ("DAN", "Daniel", 12),
    ("HOS", "Hosea", 14),
    ("JOL", "Joel", 3),
    ("AMO", "Amos", 9),
    ("OBA", "Obadiah", 1),
    ("JON", "Jonah", 4),
    ("MIC", "Micah", 7),
    ("NAM", "Nahum", 3),
    ("HAB", "Habakkuk", 3),
    ("ZEP", "Zephaniah", 3),
    ("HAG", "Haggai", 2),
    ("ZEC", "Zechariah", 14),
    ("MAL", "Malachi", 4),
    ("MAT", "Matthew", 28),
    ("MRK", "Mark", 16),
    ("LUK", "Luke", 24),
    ("JHN", "John", 21),
    ("ACT", "Acts", 28),
    ("ROM", "Romans", 16),
    ("1CO", "1 Corinthians", 16),
    ("2CO", "2 Corinthians", 13),
    ("GAL", "Galatians", 6),
    ("EPH", "Ephesians", 6),
    ("PHP", "Philippians", 4),
    ("COL", "Colossians", 4),
    ("1TH", "1 Thessalonians", 5),
    ("2TH", "2 Thessalonians", 3),
    ("1TI", "1 Timothy", 6),
    ("2TI", "2 Timothy", 4),
    ("TIT", "Titus", 3),
    ("PHM", "Philemon", 1),
    ("HEB", "Hebrews", 13),
    ("JAS", "James", 5),
    ("1PE", "1 Peter", 5),
    ("2PE", "2 Peter", 3),
    ("1JN", "1 John", 5),
    ("2JN", "2 John", 1),
    ("3JN", "3 John", 1),
    ("JUD", "Jude", 1),
    ("REV", "Revelation", 22),
]

SOURCES = {
    "english": {
        "url": (
            "https://raw.githubusercontent.com/seven1m/open-bibles/"
            "3c3298f0e12b14f279c3080851e07745d8403d0a/eng-web.usfx.xml"
        ),
        "sha256": "5ffa2626f170a109a4a96afc90775c06f0821cb4ba81ed34e63663e085708d68",
        "source": (
            "https://github.com/seven1m/open-bibles/tree/"
            "3c3298f0e12b14f279c3080851e07745d8403d0a"
        ),
    },
    "kiswahili": {
        "url": (
            "https://raw.githubusercontent.com/shemmjunior/swahili-bible-edition/"
            "1c4c805e6b01b5c60f143f7e5cc530408e78f3a1/"
            "json/full_version/swahili-bible-edition.json"
        ),
        "sha256": "3c4c4ce1c8ed76ccd96c988467c5ea37b42050271c65b4ea92cadc7f6506b187",
        "source": (
            "https://github.com/shemmjunior/swahili-bible-edition/tree/"
            "1c4c805e6b01b5c60f143f7e5cc530408e78f3a1"
        ),
    },
}

OMITTED_ENGLISH_VERSES = {
    # WEB marks these edition-specific omissions with empty source placeholders.
    ("LUK", 17, 36),
    ("ACT", 8, 37),
    ("ACT", 15, 34),
    ("ACT", 24, 7),
    ("ROM", 16, 25),
}


def download_source(source: dict[str, str]) -> bytes:
    request = urllib.request.Request(
        source["url"], headers={"User-Agent": "adventist-booklet-bible-importer"}
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        content = response.read()
    digest = hashlib.sha256(content).hexdigest()
    if digest != source["sha256"]:
        raise ValueError(f"Source checksum mismatch for {source['url']}")
    return content


def clean_text(parts: list[str]) -> str:
    return re.sub(r"\s+", " ", "".join(parts)).strip()


def parse_english(content: bytes) -> list[dict]:
    root = ET.fromstring(content)
    source_books = {
        element.attrib.get("id"): element
        for element in root.findall("book")
        if element.attrib.get("id")
    }
    result = []
    for book_id, book_name, _ in BOOKS:
        source_book = source_books.get(book_id)
        if source_book is None:
            raise ValueError(f"English source is missing {book_name} ({book_id})")

        chapters = []
        current_chapter = None
        current_verse = None

        def walk(element: ET.Element) -> None:
            nonlocal current_chapter, current_verse
            if element.tag == "c":
                current_chapter = {
                    "number": int(element.attrib["id"]),
                    "verses": [],
                }
                chapters.append(current_chapter)
                current_verse = None
            elif element.tag == "v":
                if current_chapter is None:
                    raise ValueError(f"Verse without chapter in {book_name}")
                current_verse = {
                    "number": int(element.attrib["id"]),
                    "parts": [],
                }
                current_chapter["verses"].append(current_verse)
                if element.text:
                    current_verse["parts"].append(element.text)
                if element.tail:
                    current_verse["parts"].append(element.tail)
                return
            elif element.tag == "ve":
                current_verse = None
                return
            elif element.tag in {"f", "x"}:
                if current_verse is not None and element.tail:
                    current_verse["parts"].append(element.tail)
                return
            elif current_verse is not None and element.text:
                current_verse["parts"].append(element.text)

            for child in element:
                walk(child)
            if current_verse is not None and element.tail:
                current_verse["parts"].append(element.tail)

        for child in source_book:
            walk(child)

        for chapter in chapters:
            for verse in chapter["verses"]:
                verse["text"] = clean_text(verse.pop("parts"))
        empty_verses = {
            (book_id, chapter["number"], verse["number"])
            for chapter in chapters
            for verse in chapter["verses"]
            if not verse["text"]
        }
        if empty_verses != {
            omission
            for omission in OMITTED_ENGLISH_VERSES
            if omission[0] == book_id
        }:
            raise ValueError(f"Unexpected empty verse markers in {book_name}")
        for chapter in chapters:
            chapter["verses"] = [
                verse for verse in chapter["verses"] if verse["text"]
            ]
        result.append({"id": book_id, "name": book_name, "chapters": chapters})
    return result


def parse_kiswahili(content: bytes) -> list[dict]:
    payload = json.loads(content)
    source_books = payload.get("BIBLEBOOK")
    if not isinstance(source_books, list):
        raise ValueError("Kiswahili source has no BIBLEBOOK list")
    if len(source_books) != len(BOOKS):
        raise ValueError(f"Expected 66 Kiswahili books, got {len(source_books)}")

    result = []
    for index, (book_id, _, _) in enumerate(BOOKS, start=1):
        source_book = source_books[index - 1]
        if int(source_book["book_number"]) != index:
            raise ValueError(f"Kiswahili book order mismatch at book {index}")
        chapters = []
        source_chapters = source_book["CHAPTER"]
        if isinstance(source_chapters, dict):
            source_chapters = [source_chapters]
        if not isinstance(source_chapters, list):
            raise ValueError(f"Invalid chapters for {source_book['book_name']}")
        for source_chapter in source_chapters:
            verses = [
                {
                    "number": int(source_verse["verse_number"]),
                    "text": clean_text([source_verse["verse_text"]]),
                }
                for source_verse in source_chapter["VERSES"]
            ]
            chapters.append(
                {
                    "number": int(source_chapter["chapter_number"]),
                    "verses": verses,
                }
            )
        result.append(
            {
                "id": book_id,
                "name": source_book["book_name"],
                "chapters": chapters,
            }
        )
    return result


def validate_books(language: str, books: list[dict]) -> None:
    if len(books) != len(BOOKS):
        raise ValueError(f"{language}: expected 66 books, got {len(books)}")
    for index, (book, (expected_id, expected_name, chapter_count)) in enumerate(
        zip(books, BOOKS), start=1
    ):
        if book["id"] != expected_id:
            raise ValueError(
                f"{language}: book {index} should be {expected_id}, got {book['id']}"
            )
        if len(book["chapters"]) != chapter_count:
            raise ValueError(
                f"{language}: {book['name']} should have {chapter_count} chapters, "
                f"got {len(book['chapters'])}"
            )
        for chapter_index, chapter in enumerate(book["chapters"], start=1):
            if chapter["number"] != chapter_index:
                raise ValueError(
                    f"{language}: {book['name']} has a chapter numbering gap"
                )
            verses = chapter["verses"]
            if not verses:
                raise ValueError(
                    f"{language}: {book['name']} {chapter_index} has no verses"
                )
            expected_verse_number = 1
            for verse_index, verse in enumerate(verses, start=1):
                while expected_verse_number < verse["number"]:
                    if (
                        language == "en"
                        and (book["id"], chapter_index, expected_verse_number)
                        in OMITTED_ENGLISH_VERSES
                    ):
                        expected_verse_number += 1
                    else:
                        break
                if verse["number"] != expected_verse_number:
                    raise ValueError(
                        f"{language}: {book['name']} {chapter_index} has a "
                        f"verse numbering gap at {verse['number']}"
                    )
                if not verse["text"]:
                    raise ValueError(
                        f"{language}: {book['name']} {chapter_index}:"
                        f"{verse_index} has empty text"
                    )
                expected_verse_number += 1


def write_translation(
    filename: str,
    language: str,
    name: str,
    license_name: str,
    source: str,
    books: list[dict],
) -> None:
    validate_books(language, books)
    payload = {
        "translation": {
            "language": language,
            "name": name,
            "license": license_name,
            "source": source,
        },
        "books": books,
    }
    ASSET_DIR.mkdir(parents=True, exist_ok=True)
    path = ASSET_DIR / filename
    path.write_text(
        json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )
    print(f"Wrote {path.relative_to(ROOT)} ({len(books)} books)")


def main() -> int:
    english_source = SOURCES["english"]
    english_books = parse_english(download_source(english_source))
    write_translation(
        "en.json",
        "en",
        "World English Bible (WEB)",
        "Public domain; WEB is a trademark of eBible.org.",
        english_source["source"],
        english_books,
    )

    kiswahili_source = SOURCES["kiswahili"]
    kiswahili_books = parse_kiswahili(download_source(kiswahili_source))
    write_translation(
        "sw.json",
        "sw",
        "Swahili Bible Edition",
        "MIT (as declared by the upstream repository).",
        kiswahili_source["source"],
        kiswahili_books,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
