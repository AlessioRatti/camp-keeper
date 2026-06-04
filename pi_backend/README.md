# Raspberry Pi Backend

This folder contains the Python scripts that run on the Raspberry Pi 4. It acts as the bridge between the Arduino hardware logic and the cloud.

## Responsibilities
1. **Serial Listening:** Listens to the USB serial port for JSON payloads from the Arduino Mega.
2. **Local Logging:** Saves every check-in and check-out to a local SQLite database (`inventory.db`) as a fail-safe in case the internet goes down at the warehouse.
3. **Cloud Sync:** Uses the Google Sheets API to update the master inventory document in real-time, allowing Unit Leaders to check gear availability from their phones.