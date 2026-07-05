# ESP32 PIR Motion Monitor

A standalone motion detection and security monitoring system built with **ESP32** and **MicroPython**. It uses an infrared motion sensor to detect physical activity and instantly updates the status on an OLED display.

## 🛠 Hardware Used
* **ESP32** (NodeMCU development board)
* **HC-SR501** PIR Motion Sensor
* **SSD1306** OLED Display (128x64, I2C)
* Breadboard & jumper wires

## 🔌 Wiring Diagram

### OLED Display (SSD1306)
* **GND** ➡️ ESP32 GND
* **VCC** ➡️ ESP32 3V3
* **SCL** ➡️ ESP32 D22 (GPIO 22)
* **SDA** ➡️ ESP32 D21 (GPIO 21)

### PIR Motion Sensor (HC-SR501)
* **VCC (Left pin)** ➡️ ESP32 VIN (5V)
* **OUT (Center pin)** ➡️ ESP32 D4 (GPIO 4)
* **GND (Right pin)** ➡️ ESP32 GND (Common Ground)

> ⚠️ **Note:** Turn the PIR sensor's **TIME** potentiometer fully counter-clockwise to minimize the hardware delay (approx. 3 seconds) for responsive testing.

## 🚀 How to Run
1. Connect the hardware according to the wiring diagram.
2. Install [Thonny IDE](https://thonny.org/) and flash MicroPython firmware onto your ESP32.
3. Make sure the `ssd1306.py` library is uploaded to your board.
4. Copy the code from `main.py` and run it.
5. Stand still for 10 seconds during calibration, then move your hand to test!


## Project Setup
![Hardware Setup](photo_2026-07-05_12-58-46.jpg)

## Logs and Output
![Thonny IDE Shell](photo_2026-07-05_12-58-54.jpg)
