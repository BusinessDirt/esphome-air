# Software

## Configuration

Provide one user-facing ESPHome YAML file. The user selects a model, chooses optional hardware and sets the language. Define the node identity once in the standard ESPHome fields.

```yaml
esphome:
  name: air-office
  friendly_name: Office Air
```

This fragment illustrates naming only. Keep Wi-Fi credentials and API keys in ESPHome secrets.

- **Air Mini** loads the climate sensor package. Battery mode adds a bounded wake cycle for sampling, connecting and publishing, followed by deep sleep. Provide a way to keep the device awake for updates.
- **Air Pro** loads the climate package and enables the SCD40, SGP41 and OLED by default. Allow builders to omit optional modules. The display should show only configured measurements.

Test package selection before committing to substitution names. Omitted modules should leave no sensor references, polling attempts or empty Home Assistant entities. Reject unsupported combinations such as battery mode on Pro during validation.

## Planned repository layout

Follow ESPHome Vitodens where it applies. Add directories as their contents become available.

| Path | Purpose |
| --- | --- |
| `docs/examples/` | Complete user configuration and setup notes |
| `src/packages/` | Shared ESPHome YAML, model profiles and optional modules |
| `src/home-assistant/` | Dashboard templates and localized output |
| `src/translations/` | Shared labels keyed by stable identifiers |
| `scripts/` | Validation and translation tools |
| `tests/` | Configuration and dashboard checks |
| `.github/workflows/` | Automated checks for supported builds |

Start with built-in ESPHome components. Custom C++ components and Doxygen are outside the initial scope.

## Languages

Use English for code, comments, documentation and default labels. Limit translations to ESPHome YAML and Home Assistant. Keep internal identifiers independent of translated labels. Start with English and German examples and check that switching languages preserves sensor references.
