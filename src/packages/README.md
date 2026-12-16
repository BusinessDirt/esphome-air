# ESPHome packages

[core.yaml](core.yaml) selects the prototype board, ESP-IDF and logging. The table below describes planned additions.

Keep the device name and friendly name in the [user configuration](../../docs/examples/). Use built-in ESPHome components for the first implementation.

| Package responsibility | Air Mini | Air Pro |
| --- | --- | --- |
| Shared BME280 readings | Required | Required |
| Battery wake and sleep cycle | Optional | Unsupported |
| SCD40, SGP41 and OLED | Unsupported | Each enabled by default and independently removable |

Keep each optional module's polling and sensor references together so omitting the package removes both. Check that the display works with each sensor omitted. Validate package selection before documenting public substitutions.

When adding localized substitutions, generate `generated/<language>.yaml` from the [catalogs](../translations/). Use stable IDs for sensor references in every language.
