#include <SPI.h>
#include <MFRC522v2.h>
#include <MFRC522DriverSPI.h>
#include <MFRC522DriverPinSimple.h>
#include <MFRC522Debug.h>

#define SS_PIN 10
#define BUTTON_PIN 8

// Create instances for SPI communication and RFID reader
MFRC522DriverPinSimple ss_pin(SS_PIN);  // Configurable pin for SS
MFRC522DriverSPI driver(ss_pin);  // Create SPI driver
MFRC522 mfrc522(driver);  // Create MFRC522 instance

void setup() {
  Serial.begin(9600);  // Initialize serial communications with the PC for debugging.
  while (!Serial);  // Wait until the Serial Monitor is opened (if needed)
  
  mfrc522.PCD_Init();  // Init MFRC522 board.
  MFRC522Debug::PCD_DumpVersionToSerial(mfrc522, Serial);  // Show details of PCD
  
  pinMode(BUTTON_PIN, INPUT);
  
  Serial.println(F("System initialized. Scan an RFID tag or press the button."));
}

void loop() {
  // Check if the button is pressed
  if (digitalRead(BUTTON_PIN) == LOW) {
    Serial.println("Button pressed");
    delay(1000); // Debounce delay
  }
  
  // Check if a new RFID card is present
  if (mfrc522.PICC_IsNewCardPresent()) {
    if (mfrc522.PICC_ReadCardSerial()) {
      String uidString = "";
      for (byte i = 0; i < mfrc522.uid.size; i++) {
        uidString += String(mfrc522.uid.uidByte[i], HEX);
      }
      
      uidString.toUpperCase();  // Convert UID to uppercase for comparison
      
      if (uidString == "F3B853F7") {
        Serial.println("Bus 1 is coming");
      } else {
        Serial.println("Bus 2 is coming");
      }
      
      MFRC522Debug::PICC_DumpToSerial(mfrc522, Serial, &(mfrc522.uid));  // Dump card details for debugging
      delay(1000); // Debounce delay
    } else {
      Serial.println("Failed to read card serial");
    }
  }
}
