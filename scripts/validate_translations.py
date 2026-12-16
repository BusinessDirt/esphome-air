"""Check the shared ESPHome and Home Assistant label catalogs."""

import json
from pathlib import Path

CATALOGS = Path(__file__).resolve().parents[1] / "src" / "translations"


def unique_labels(pairs):
    labels = {}
    for key, value in pairs:
        if key in labels:
            raise ValueError(f"duplicate key {key!r}")
        labels[key] = value
    return labels


def read_catalog(path):
    try:
        labels = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_labels)
        if not isinstance(labels, dict) or not labels:
            raise ValueError("expected a nonempty object")
        for key, value in labels.items():
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"expected a nonempty label for {key!r}")
        return labels
    except ValueError as error:
        raise ValueError(f"{path.name} — {error}") from error


def validate(directory):
    reference = read_catalog(directory / "en.json")
    if not (directory / "de.json").is_file():
        raise ValueError("missing de.json")
    for path in sorted(directory.glob("*.json")):
        if path.name == "en.json":
            continue
        labels = read_catalog(path)
        missing = sorted(reference.keys() - labels.keys())
        extra = sorted(labels.keys() - reference.keys())
        if missing or extra:
            raise ValueError(f"{path.name} — missing {missing}, unexpected {extra}")


if __name__ == "__main__":
    try:
        validate(CATALOGS)
    except (OSError, ValueError) as error:
        raise SystemExit(str(error)) from error
