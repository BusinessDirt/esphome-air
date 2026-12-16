# Roadmap

The proposed build order starts with the shared climate sensor and adds one hardware option at a time.

## 1. Air Mini over USB

- [ ] Select the board and BME280 breakout. Document wiring and I²C address.
- [ ] Validate and compile the central YAML with the Mini profile.
- [ ] Confirm temperature, humidity and pressure in Home Assistant after a cold start and a Wi-Fi interruption.

## 2. Air Mini on battery

- [ ] Measure a complete wake and sleep cycle, including time spent reconnecting.
- [ ] Verify that readings reach Home Assistant before sleep and that the device returns to sleep when the network is unavailable.
- [ ] Test the update procedure and use measured consumption to select the battery and reporting interval.

## 3. Air Pro

- [ ] Bring up the SCD40, SGP41 and OLED individually, then test the full assembly.
- [ ] Check gas sensor compensation and startup behavior. Keep unavailable readings off the display until valid data arrives.
- [ ] Compile supported module combinations and check the dashboard with optional modules absent.

## 4. Enclosures and release preparation

- [ ] Test fit, airflow, temperature bias and USB-C access in all three enclosures.
- [ ] Validate English and German labels in ESPHome and Home Assistant.
- [ ] Run configuration checks in CI and reproduce each build from the published example.
- [ ] Publish parts lists, wiring diagrams and assembly steps in the wiki.
