# Adventist Booklet

Adventist Booklet is a structured, open-source project for building a mobile and web reading
experience for Bible texts, hymns, lessons, devotionals, books, and topics.

The repository separates application code from content. This keeps editorial review, licensing,
import tooling, and schema validation independent of the client implementation.

## Repository layout

- `app/` - Mobile/web client application.
- `content/schemas/` - JSON schemas for all supported content types.
- `content/sample-data/` - Small, original sample records for local development and tests.
- `scripts/` - Importers, converters, and validation utilities.
- `docs/` - Architecture notes, licensing guidance, and roadmap.
- `.github/workflows/` - Automated validation and CI checks.

## Getting started

The client framework has not been selected. Application setup instructions will live in `app/README.md`.

To validate sample content locally:

```bash
python3 -m pip install jsonschema
python3 scripts/validate_content.py
```

## Content licensing

Only add content that is public domain, openly licensed, or covered by documented permission.
Do not place copyrighted text, translations, hymns, or books into the repository without the
appropriate rights and attribution. See `docs/licensing-checklist.md`.

## Contributing

1. Use a content schema for every importable content type.
2. Keep sample records original and small.
3. Run the content validation script before opening a pull request.
4. Document copyright and licensing decisions in `docs/`.
