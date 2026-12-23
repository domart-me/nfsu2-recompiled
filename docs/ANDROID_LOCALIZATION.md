# Android launcher localization and fork updates

Use **App language** in the launcher to select English, Deutsch or Español. A fresh install and missing or invalid preferences always use English, regardless of the phone language. A selection is saved before the launcher is recreated and is used by the game and GPU probe activities too. This controls only Android UI text; **Game language** continues to select among the original `LANGUAGES/*.bin` files and does not change when the UI language changes.

## Maintaining translations

- Add translatable strings to the corresponding XML catalog under `android/app/src/main/res/values`, `values-de` and `values-es`. Use the same keys and positional format arguments in all three catalogs. Keep brand names and language picker autonyms as non-translatable default resources.
- Resolve resources from the activity or another context wrapped by `AppLanguage` at the point of use; do not cache translated text in static fields. Option values, game-language identifiers, filenames and runtime interfaces must remain stable.
- Run `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p 'test_*.py'`. `tests/AppLanguageTest.java` also checks the locale policy without needing a device. On an ARM64 Android device, check a fresh install on a German or Spanish system, switch EN → DE → ES → EN via **App language**, relaunch after a non-English selection, and confirm the independent game-language setting is unchanged.
- The original game text, developer release notes, native diagnostic details and pre-existing generated mod instructions are not translated by the UI picker.

## Fork release handoff

The updater checks `domart-me/nfsu2-recompiled` for the latest stable release, fetches release notes from the same fork, and uses a separate metadata cache. Existing update history and upstream support/attribution links are unchanged. GitHub must expose the fork and release publicly for anonymous checks. Use a numeric `vX.Y.Z` tag corresponding to `versionName`, a monotonically increasing `versionCode`, and an asset named `*-arm64.apk` (or `*-armeabi-v7a.apk` if a separate ARMv7 build is published). Verify both latest and tagged-release API responses and download the exact APK anonymously once published.

Retain the fork signing key securely for future updates and keep the package ID `com.nfsu2.androidevolved`. Old upstream APKs cannot switch channels remotely. The fork APK has a different signer and cannot replace an upstream installation in place: back up or export saves and other app data before uninstalling upstream and installing the fork APK manually.

The local ARM64 packaging workflow recompiles Java and resources with SDK 35, then reuses the six native libraries byte-for-byte from the publisher-checksummed upstream v0.14.21 APK. It does not rebuild the native game runtime. `package-arm64.sh` is in the local build directory; its signer inputs stay outside this checkout.
