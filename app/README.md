# App

The client implementation uses Flutter.

The app should consume only validated content from `content/sample-data/` during development and
document its framework-specific setup here.

## Getting started

From this directory:

```bash
flutter pub get
flutter run
```

Support contact actions are implemented in `lib/support_section.dart`.

The donation form in `lib/donation_section.dart` accepts a positive KES amount, a Kenyan payer
number, and M-Pesa or Airtel Money selection. It does not initiate a payment yet. To send real
payment prompts, configure approved merchant accounts and a secure backend that integrates each
provider's payment API, verifies callbacks, and keeps API credentials off the client. The
recipient `0758690110` must be onboarded in the appropriate merchant/till/paybill configuration;
the app must not treat a personal phone number as a configured merchant account.
