# Bible Content

The app bundles the 66-book Protestant canon in English and Kiswahili. Text is
normalized into `app/assets/bibles/` from pinned upstream editions; the importer
checks book order, chapter counts, source verse numbering, and non-empty verse
text before writing assets.

Run `python3 scripts/import_bibles.py` to fetch the pinned sources and rebuild
the app assets. The script verifies source SHA-256 checksums before importing.

| Language | Edition | Source | License |
| --- | --- | --- | --- |
| English (`en`) | World English Bible (WEB) | [seven1m/open-bibles](https://github.com/seven1m/open-bibles/tree/3c3298f0e12b14f279c3080851e07745d8403d0a) | Public domain; “World English Bible” is a trademark of eBible.org. |
| Kiswahili (`sw`) | Swahili Bible Edition | [shemmjunior/swahili-bible-edition](https://github.com/shemmjunior/swahili-bible-edition/tree/1c4c805e6b01b5c60f143f7e5cc530408e78f3a1) | MIT, as declared by the upstream repository; its README does not identify a separate translation edition. |

Nandi (`niq`, edition NIQNFB) is not bundled. The source and permission
information are recorded in [`../data/nandi/LICENSE-PENDING.md`](../data/nandi/LICENSE-PENDING.md);
do not add Nandi scripture text until written permission and license terms are
confirmed.

The WEB source intentionally leaves Luke 17:36, Acts 8:37, Acts 15:34,
Acts 24:7, and Romans 16:25 empty. The importer omits those empty placeholders
while preserving the surrounding source verse numbers.
