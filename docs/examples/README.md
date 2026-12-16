# USB setup

Use a Seeed Studio XIAO ESP32-C3 and a USB data cable. The board is a provisional target. The starter needs no sensors or additional wiring.

## Prepare a local device

Run these commands from the repository root with Python 3.12 and OpenSSL. Use a fresh device directory for each board. Keep it one level below `local/` so the relative package include in [air.yaml](air.yaml) resolves.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
mkdir -p local
mkdir local/office
cp docs/examples/air.yaml local/office/
cp docs/examples/secrets.example.yaml local/office/secrets.yaml
openssl rand -base64 32
```

Paste the generated key into `air_api_key` in `local/office/secrets.yaml` and set `wifi_ssid` and `wifi_password`. Keep the key private. Set a unique `esphome.name` and a descriptive `esphome.friendly_name` in `local/office/air.yaml`. Git ignores the entire `local/` directory.

## Install and connect

Connect the board, run the following commands and choose the board's USB serial port when prompted.

```sh
esphome config local/office/air.yaml
esphome run local/office/air.yaml
```

Check the serial logs for a Wi-Fi connection. In Home Assistant, add the ESPHome integration using the device's IP address and the same API key. The starter exposes no measurement entities. Use USB for subsequent installs as well. Over-the-air updates are disabled.
