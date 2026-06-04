"""
CampKeeper - Raspberry Pi Backend
Reads directional RFID data from the Arduino Mega over USB,
logs it to a local SQLite database, and updates a Google Sheet.
"""

import os
import serial
import json
import sqlite3
import datetime
# import gspread
# from google.oauth2.service_account import Credentials

# Configuration
SERIAL_PORT = os.environ.get('CAMPKEEPER_SERIAL_PORT', '/dev/ttyACM0')
BAUD_RATE = 115200
SHEET_ID = os.environ.get('CAMPKEEPER_GOOGLE_SHEET_ID', 'your_google_sheet_id_here')
CREDENTIALS_FILE = os.environ.get('CAMPKEEPER_GOOGLE_CREDENTIALS_FILE', 'credentials.json')

def setup_database():
    """Initializes the local SQLite database for offline backup."""
    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            epc TEXT NOT NULL,
            direction TEXT NOT NULL,
            synced INTEGER DEFAULT 0
        )
    ''')
    conn.commit()
    return conn

def sync_to_google_sheets(epc, direction):
    """SKELETON: Function to update the Google Sheet."""
    # scopes = ['https://www.googleapis.com/auth/spreadsheets']
    # creds = Credentials.from_service_account_file(CREDENTIALS_FILE, scopes=scopes)
    # client = gspread.authorize(creds)
    # sheet = client.open_by_key(SHEET_ID).sheet1
    # sheet.append_row([str(datetime.datetime.now()), epc, direction])
    print(f"[Cloud Sync] Tag {epc} marked as {direction} in Google Sheets using {CREDENTIALS_FILE}.")

def main():
    print("CampKeeper Backend Initializing...")
    db_conn = setup_database()
    
    try:
        # Connect to the Arduino
        arduino = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
        print(f"Connected to Arduino on {SERIAL_PORT}")
        
        while True:
            if arduino.in_waiting > 0:
                line = arduino.readline().decode('utf-8').strip()
                
                # Parse the JSON payload from the Arduino
                try:
                    data = json.loads(line)
                    epc = data.get("epc")
                    direction = data.get("direction")
                    
                    if epc and direction:
                        print(f"[Local Log] {direction} detected for equipment {epc}")
                        
                        # 1. Save to local SQLite database
                        cursor = db_conn.cursor()
                        cursor.execute(
                            "INSERT INTO transactions (epc, direction) VALUES (?, ?)", 
                            (epc, direction)
                        )
                        db_conn.commit()
                        
                        # 2. Push to Google Sheets
                        sync_to_google_sheets(epc, direction)
                        
                except json.JSONDecodeError:
                    # Ignore partial serial lines or startup messages from the Arduino
                    pass
                    
    except KeyboardInterrupt:
        print("\nShutting down CampKeeper backend.")
    finally:
        db_conn.close()

if __name__ == '__main__':
    main()
