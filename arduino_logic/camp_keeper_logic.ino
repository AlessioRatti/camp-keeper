/*
 * CampKeeper - RFID Directional Logic (prototype)
 * Board: Arduino Mega 2560
 *
 * NOTE: This sketch is a prototype / skeleton implementation.
 * It outlines the dual-reader directional logic but does not yet
 * include a fully working tag polling and sequence evaluation flow.
 *
 * This code manages two separate SparkFun M6E Nano UHF RFID readers.
 * It polls both readers to detect the same EPC (Electronic Product Code) tag
 * and determines whether equipment is leaving or returning.
 */

#include <SparkFun_UHF_RFID_Reader.h>

// Instantiate the two reader objects
RFID readerIn;  // Antenna positioned inside the warehouse
RFID readerOut; // Antenna positioned outside the door

// Variables for logic timing (to be tuned during physical testing)
unsigned long readTimeout = 2000; // Time window to complete a directional read

void setup() {
  // 1. Initialize communication with the Raspberry Pi
  Serial.begin(115200);
  Serial.println("CampKeeper: Arduino Mega Initialized.");

  // 2. Initialize Reader IN on Hardware Serial 1 (Pins 18 & 19)
  Serial1.begin(115200);
  if (readerIn.begin(Serial1)) {
    Serial.println("Reader IN connected successfully.");
    // TODO: Set region (e.g., REGION_EUROPE) and read power here
  } else {
    Serial.println("ERROR: Could not connect to Reader IN.");
  }

  // 3. Initialize Reader OUT on Hardware Serial 2 (Pins 16 & 17)
  Serial2.begin(115200);
  if (readerOut.begin(Serial2)) {
    Serial.println("Reader OUT connected successfully.");
    // TODO: Set region and read power here
  } else {
    Serial.println("ERROR: Could not connect to Reader OUT.");
  }
}

void loop() {
  // SKELETON LOGIC FOR DIRECTIONAL DETECTION

  // Step 1: Poll Reader IN
  // if (readerIn.checkIfTagDetected()) {
  //    String tagEPC = readerIn.getTagEPC();
  //    // Mark timestamp for this tag on the IN antenna
  // }

  // Step 2: Poll Reader OUT
  // if (readerOut.checkIfTagDetected()) {
  //    String tagEPC = readerOut.getTagEPC();
  //    // Mark timestamp for this tag on the OUT antenna
  // }

  // Step 3: Evaluate Sequence
  // If a tag is seen by IN, and then by OUT within the timeout window:
  //    Direction = "CHECKOUT" (Gear is leaving)
  //    sendToPi(tagEPC, "CHECKOUT");
  
  // If a tag is seen by OUT, and then by IN within the timeout window:
  //    Direction = "RETURN" (Gear is coming back)
  //    sendToPi(tagEPC, "RETURN");

  delay(50); // Small delay to prevent overwhelming the serial buffer
}

// Function to format and send data to the Raspberry Pi over USB
void sendToPi(String epc, String direction) {
  // Formatting as a simple JSON string for the Python script to easily parse
  Serial.print("{\"epc\": \"");
  Serial.print(epc);
  Serial.print("\", \"direction\": \"");
  Serial.print(direction);
  Serial.println("\"}");
}