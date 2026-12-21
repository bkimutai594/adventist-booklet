# Adventist Booklet

An offline-ready booklet and study reader bringing together Bibles (multi-language), hymns,
Sabbath School lessons, devotionals, books, and Bible topics.

## Modules

- **Bibles:** Multi-language scripture verses indexed by book, chapter, and verse
- **Hymns:** Hymnal index with search by number, title, and lyrics
- **Lessons:** Quarterly Sabbath School study guides by language and track
- **Devotionals:** Daily readings keyed by `MM-DD`
- **Books:** Chapters and section-anchored booklets
- **Bible Topics:** Topical study guides linking scripture, books, and hymns

The repository separates application code from content. This keeps editorial review, licensing,
import tooling, and schema validation independent of the client implementation.

## Repository layout

- `app/` - Mobile/web client application.
- `content/schemas/` - JSON schemas for all supported content types.
- `content/sample-data/` - Small, original sample records for local development and tests.
- `scripts/` - Importers, converters, and validation utilities.
- `docs/` - Architecture notes, licensing guidance, and roadmap.
- `.github/workflows/` - Automated validation and CI checks.

## Getting Started

1. Clone the repository:

   ```bash
   git clone https://github.com/bkimutai594/adventist-booklet.git
   cd adventist-booklet
   ```

2. Create a local Python environment and install the validator:

   ```bash
   python3 -m venv .venv
   .venv/bin/python -m pip install jsonschema
   ```

3. Validate sample content:

   ```bash
   .venv/bin/python scripts/check_formatting.py
   .venv/bin/python scripts/validate_content.py
   ```

The client framework has not been selected. Application setup instructions will live in `app/README.md`.

### First Git Commands to Publish

For a new local checkout that is not yet connected to GitHub, create an empty repository on
GitHub without initializing a conflicting README, then run:

```bash
git init
git add .
git commit -m "chore: initial repository layout for adventist booklet app"
git branch -M main
git remote add origin https://github.com/bkimutai594/adventist-booklet.git
git push -u origin main
```

## Content licensing

Only add content that is public domain, openly licensed, or covered by documented permission.
Do not place copyrighted text, translations, hymns, or books into the repository without the
appropriate rights and attribution. See `docs/licensing-checklist.md`.

## Support

Support contact options are available in [`docs/support.md`](docs/support.md).

## Contributing

1. Use a content schema for every importable content type.
2. Keep sample records original and small.
3. Run the content validation script before opening a pull request.
4. Document copyright and licensing decisions in `docs/`.
