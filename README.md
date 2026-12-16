# ESPHome Air

ESPHome Air is a family of indoor climate monitors for Home Assistant. The [starter configuration](docs/examples/air.yaml) targets the Seeed Studio XIAO ESP32-C3 prototype. It enables logging, Wi-Fi and the encrypted Home Assistant API. Both models share this baseline. Sensors, battery mode and the display are still planned.

| Model | Planned measurements | Power |
| --- | --- | --- |
| Air Mini | Temperature, relative humidity and pressure | USB-C or optional battery |
| Air Pro | Mini measurements plus CO₂, VOC index and NOx index, with an OLED readout | USB-C |

Follow the [USB setup guide](docs/examples/) to try the starter. See the [project plan](docs/planning/README.md) for hardware choices and the [roadmap](docs/planning/roadmap.md) for verification progress.

## Repository guide

- [Device setup](docs/examples/) covers local configuration and secrets.
- [ESPHome packages](src/packages/) provide the shared board configuration.
- [Home Assistant](src/home-assistant/) covers dashboard templates and entity references.
- [Translation catalogs](src/translations/) contain the shared English and German labels.

See [development](docs/development.md) for the local checks and contribution workflow.
