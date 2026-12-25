#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
APP_DIR="${REPO_ROOT}/app"
FLUTTER_DIR="/tmp/flutter-sdk"
FLUTTER_CHANNEL="${FLUTTER_CHANNEL:-stable}"

if [ ! -d "${FLUTTER_DIR}" ]; then
  git clone --depth 1 --branch "${FLUTTER_CHANNEL}" https://github.com/flutter/flutter.git "${FLUTTER_DIR}"
else
  git -C "${FLUTTER_DIR}" fetch --depth 1 origin "${FLUTTER_CHANNEL}"
  git -C "${FLUTTER_DIR}" checkout "${FLUTTER_CHANNEL}"
  git -C "${FLUTTER_DIR}" pull --ff-only origin "${FLUTTER_CHANNEL}"
fi

export PATH="${FLUTTER_DIR}/bin:${PATH}"

flutter --version
flutter config --enable-web

cd "${APP_DIR}"
flutter pub get
flutter build web --release
