# App

The client implementation uses Flutter.

The app bundles validated, offline-ready content from `assets/`. Run the repository
content validation scripts after changing app assets or sample data.

## Getting started

From this directory:

```bash
flutter pub get
flutter run
```

Support contact actions are implemented in `lib/support_section.dart`.

The Bible reader bundles the English World English Bible and the Kiswahili
Swahili Bible Edition for offline reading. Edition and license information, the
import command, and the Nandi permission status are documented in
[`../docs/bible-content.md`](../docs/bible-content.md). The app credits Brian Kimutai
as its developer.

The quarterly reader includes an original 13-week Q1 2027 study plan from Mark
for adults, youth, and children in English and Kiswahili. Nandi lessons remain
unavailable until an authorized translation is provided. See
[`../docs/quarterly-lessons.md`](../docs/quarterly-lessons.md).

The hymn directory lists the requested language collections and opens the
Hymnary.org and AdventBuddy hymnals pages. It does not copy hymn lyrics or claim
that those websites license redistribution. See
[`../docs/hymn-catalog.md`](../docs/hymn-catalog.md).

The daily devotional reader includes the complete 2027 series in English and
Kiswahili, with Bible references, explanations, reflection prompts, and prayers.
Run `python3 scripts/build_devotionals.py` to regenerate the original content.

The Sabbath sermons section includes 52 original 2027 topics, readings, and
explanations in English and Kiswahili. Run `python3 scripts/build_sermons.py`
to regenerate it; see [`../docs/sermons.md`](../docs/sermons.md).

The prayer guide contains ten original prayers and displays each complete
referenced passage from the selected English or Kiswahili Bible. See
[`../docs/prayers.md`](../docs/prayers.md).

The donation form in `lib/donation_section.dart` accepts a positive KES amount, a Kenyan payer
number, and M-Pesa or Airtel Money selection. It does not initiate a payment yet. To send real
payment prompts, configure approved merchant accounts and a secure backend that integrates each
provider's payment API, verifies callbacks, and keeps API credentials off the client. The
recipient `0758690110` must be onboarded in the appropriate merchant/till/paybill configuration;
the app must not treat a personal phone number as a configured merchant account.
