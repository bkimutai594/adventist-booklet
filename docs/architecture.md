# Architecture

The repository separates content and presentation:

- `content/schemas/` defines import and storage contracts.
- `content/sample-data/` provides deterministic local development fixtures.
- `scripts/` converts external sources and validates repository content.
- `app/` presents validated content through a mobile or web client.

Production content should retain stable IDs, source metadata, and license information. The import
pipeline should reject missing licenses and malformed records before content reaches the app.
