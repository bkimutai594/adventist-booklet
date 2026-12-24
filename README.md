# Adventist Booklet

An offline-ready booklet and study reader bringing together Bibles (multi-language), hymns,
Sabbath School lessons, devotionals, books, and Bible topics.

## Modules

- **Bibles:** English and Kiswahili scripture in a chapter-and-verse reader; Nandi
  (`niq`, NIQNFB) is awaiting permission before its text can be included.
- **Hymns:** Hymnal index with search by number, title, and lyrics
- **Lessons:** Quarterly Sabbath School studies for adults, youth, and children;
  Q1 2027 is available in English and Kiswahili, with Nandi translation pending.
- **Devotionals:** Daily Bible readings, explanations, reflection questions, and
  prayers for every day of 2027 in English and Kiswahili.
- **Prayer guide:** Ten days of original bilingual prayers with full Bible
  passages displayed from the bundled English and Kiswahili editions.
- **Sabbath sermons:** 52 original 2027 sermon topics with Bible readings and
  explanations in English and Kiswahili.
- **Hymns:** Source-linked directory for traditional and current English, Nandi,
  Kiswahili, Tienwogikab Kalenjin, Luo, and Chinese collections. Lyrics and hymn
  numbers are not copied pending authorized, verifiable sources.
- **Devotionals:** Daily readings keyed by `MM-DD`
- **Books:** Chapters and section-anchored booklets
- **Bible Topics:** Topical study guides linking scripture, books, and hymns

The repository separates application code from content. This keeps editorial review, licensing,
import tooling, and schema validation independent of the client implementation.

Bible editions, source licenses, and the reproducible import process are documented in
[`docs/bible-content.md`](docs/bible-content.md). The app identifies the developer as Brian Kimutai.

## Repository layout

- `app/` - Mobile/web client application.
- `content/schemas/` - JSON schemas for all supported content types.
- `content/sample-data/` - Small, original sample records for local development and tests.
- `app/assets/` - Validated, bundled Bible, quarterly, devotional, and sermon content,
  plus the source-linked hymn collection directory.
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
   .venv/bin/python -m pip install -r requirements.txt
   ```

3. Validate sample content:

   ```bash
   .venv/bin/python scripts/check_formatting.py
   .venv/bin/python scripts/validate_content.py
   ```

## Deployment

The Flutter client can be deployed to Netlify using the repository-root `netlify.toml`.
Netlify builds from `app/` with Flutter 3.50.4, generates the Flutter web scaffold, and
publishes `app/build/web`.
The app is currently an offline, bundled-content client: the Python scripts validate and
prepare content but do not provide a runtime API backend. No API routes or application
environment variables are required for deployment.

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
