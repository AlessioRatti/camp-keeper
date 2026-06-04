# Arduino Directional Logic

This folder contains the firmware for the Arduino Mega 2560. 

## Hardware Wiring
* **Reader IN (SparkFun M6E Nano):** Connected to `Serial1` (TX1 Pin 18, RX1 Pin 19)
* **Reader OUT (SparkFun M6E Nano):** Connected to `Serial2` (TX2 Pin 16, RX2 Pin 17)
* **Raspberry Pi 4:** Connected via standard USB (Main `Serial`)

## Dependencies
This code requires the [SparkFun UHF RFID Reader Library](https://github.com/sparkfun/SparkFun_UHF_RFID_Reader_Arduino_Library) to interface with the ThingMagic modules.