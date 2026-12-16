# Development

Read the [contributor instructions](../AGENTS.md) and [project plan](planning/README.md) before editing. Work on a task branch and keep prototype builds in the ignored `local/` directory.

## Checks

Run the same checks as [CI](../.github/workflows/ci.yml) from the repository root with Bash, OpenSSL and Python 3.12. The first compile downloads the ESP32 toolchain.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
bash tests/check.sh
```

The [test runner](../tests/check.sh) validates the translation catalogs and runs the validator's unit tests. It then validates and compiles the shared [starter](examples/air.yaml) in a temporary directory with placeholder Wi-Fi settings and a fresh API key. There is one build until model profiles are added. Record physical tests separately in the [roadmap](planning/roadmap.md).

## Shared labels

Use [en.json](../src/translations/en.json) as the reference for measurement keys. Add the same keys to [de.json](../src/translations/de.json) and any other catalogs. Keep units in sensor metadata so a label can be reused on the dashboard.

To add a language, copy the English catalog to a new language code in [src/translations](../src/translations/), translate the values and run the [validator](../scripts/validate_translations.py).

```sh
python3 scripts/validate_translations.py
```

The catalogs currently cover the shared climate measurements. When adding a generator, edit the catalogs and dashboard templates first and review generated changes alongside their sources.
