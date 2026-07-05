from machine import Pin, I2C
import ssd1306
import time

# OLED Display setup (Pins D22 and D21)
i2c = I2C(0, scl=Pin(22), sda=Pin(21))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

# PIR Motion Sensor setup (Pin D4)
pir = Pin(4, Pin.IN)

print("Calibrating... Please sit still for 10 seconds.")
oled.fill(0)
oled.text("Calibrating...", 10, 25)
oled.show()
time.sleep(10)

print("System active!")

while True:
    oled.fill(0)  # Clear the screen
    
    oled.text("PIR MONITOR", 20, 0)
    oled.text("----------------", 0, 12)
    
    # Check the motion sensor status
    if pir.value() == 1:
        oled.text("MOTION DETECTED!", 0, 35)
        print("🚨 Motion detected!")
    else:
        oled.text("Status: Quiet", 10, 35)
        print("🟢 Quiet")
        
    oled.show()  # Display the updates on the screen
    time.sleep(0.2)  # Check 5 times per second
