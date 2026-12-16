#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/validate_translations.py
python3 -m unittest discover -s tests -v

# Mirror the example's relative include path without reading local credentials.
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/docs/examples" "$tmp/src"
cp -R src/packages "$tmp/src/"
cp docs/examples/air.yaml "$tmp/docs/examples/"
sed "s|replace-with-output-of-openssl-rand-base64-32|$(openssl rand -base64 32)|" \
  docs/examples/secrets.example.yaml > "$tmp/docs/examples/secrets.yaml"

config="$tmp/docs/examples/air.yaml"
esphome config "$config" >/dev/null
esphome compile "$config"
