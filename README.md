# Digital Quartermaster: Open-Source RFID Tracking Portal

A fully automated, hands-free UHF RFID portal designed to modernize equipment management for scout groups and non-profit youth organizations. 

Managing tents, stoves, and pioneer equipment during chaotic departure and return times often leads to lost gear and financial strain for volunteer organizations. This project eliminates manual check-outs by utilizing commercial-grade RFID technology and affordable microcontrollers to automatically log inventory in and out of the warehouse.

## Core Features

* **Hands-Free Operation:** Automatically detects equipment as it is carried through the warehouse doors.
* **Directional Awareness:** Uses a dual-antenna system to autonomously determine if gear is being checked out for a camp or returned to storage.
* **Cloud Sync:** Instantly updates a shared Google Sheet so Unit Leaders always know what equipment is available in real-time.
* **Cost-Effective:** Replaces €3,000+ commercial enterprise portals with an accessible, open-source ~€1000 alternative.

---

## System Architecture

The portal operates on a "Hybrid" edge-computing architecture to ensure maximum reliability and speed during peak load-in times.

* **Hardware Logic (Arduino Mega 2560):** Handles real-time polling of the RFID readers. It determines the direction of the item by analyzing which antenna detects the tag first.
* **RFID Engines (2x SparkFun M6E Nano / Jadak ThingMagic):** The high-performance core of the system, capable of bulk-reading dozens of tags simultaneously as a pallet of gear passes by.
* **Central Processor (Raspberry Pi 4):** Acts as the brain. It receives the directional data from the Arduino, logs the transaction in a local SQLite database, and pushes the update to the Google Sheets API.

---

## Bill of Materials (BOM)

| Component | Quantity | Purpose |
| :--- | :--- | :--- |
| **SparkFun M6E Nano** | 2 | Primary UHF RFID reading engines |
| **9dBi Circular Antennas** | 2 | Wide-area tag detection |
| **Arduino Mega 2560** | 1 | Microcontroller for directional logic |
| **Raspberry Pi 4** | 1 | Database and API management |
| **LMR-240 Cables & Adapters**| 1 | Low-loss shielded routing |
| **Assorted UHF Tags** | 100+ | On-metal and canvas adhesive tracking |

---

## Installation & Setup

### 1. Hardware Assembly
Connect the two M6E Nano boards to the Arduino Mega via hardware serial ports. Route the LMR-240 cables from the Nanos to the 9dBi antennas mounted on opposite sides of the warehouse door frame. 

### 2. Software Configuration
Flash the Arduino code provided in `/arduino_logic` to handle the dual-reader sequencing. Install the Python requirements on the Raspberry Pi from the `/pi_backend` folder.

### 3. Google Sheets API
You will need a Google Cloud Platform account to generate API credentials. Place your `credentials.json` file in the root backend directory to enable cloud syncing.

---

## Call for Sponsors 

We are actively seeking hardware sponsorship for the core RFID components of this build. 

If you represent a hardware manufacturer (such as **SparkFun** or **Jadak**) and are interested in supporting open-source engineering for non-profit youth organizations, please reach out. Sponsors will be prominently featured here in the repository, and we will provide comprehensive, high-quality case studies and documentation of the hardware deployed in a real-world, high-traffic environment.

---

## License

This project is licensed under the MIT License. Other scout groups and volunteer organizations are encouraged to fork, modify, and deploy this system to protect their own gear.
