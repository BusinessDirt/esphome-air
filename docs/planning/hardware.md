# Hardware

## Models and enclosures

| Model | Enclosure | Power | Planned components |
| --- | --- | --- | --- |
| Air Mini | Air Mini | USB-C | BME280 |
| Air Mini | Air Mini Battery | Rechargeable battery, USB-C charging | BME280, optional battery gauge |
| Air Pro | Modular Air Pro | Continuous USB-C power | BME280, SCD40, SGP41, OLED |

The BME280 provides temperature, relative humidity and pressure. Air Pro adds CO₂ measurements from the SCD40 and VOC and NOx indices from the SGP41. Show the gas readings as indices to distinguish them from CO₂ in ppm. The MQ-135 is out of scope.

Design the modular Pro enclosure so builders can omit optional modules without changing the mounting points for the rest. Separate the BME280 from heat sources. Compare readings with the enclosure open and closed before finalizing the vent layout.

## Prototype choices to verify

- Try a Seeed Studio XIAO ESP32-C3 across both models to share a pinout and simplify assembly. Confirm I²C wiring, module addresses, available space and power budget with the full Pro build.
- Test an SSD1306 OLED for contrast, readability and fit. Record the panel dimensions before designing the front opening.
- Start the battery prototype with a 2,000 mAh LiPo and a five-minute reporting interval. Compare voltage measurement with an optional MAX17048 fuel gauge. Decide whether to include a power switch and a wake button.

Measure current during sleep, sampling, Wi-Fi connection and transmission. Include failed connection attempts in the estimate. Treat two to four months per charge as a design target until measured on the assembled device.
