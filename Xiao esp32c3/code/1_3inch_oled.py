from machine import Pin, SoftI2C
import sh1106

# Initialize I2C (Using default ESP32 pins: SCL=GPIO22, SDA=GPIO21)
i2c = SoftI2C(scl=Pin(7), sda=Pin(6), freq=400000)

# Initialize display
display = sh1106.SH1106_I2C(128, 64, i2c, addr=0x3c)

# Rotate the display 180 degrees
display.rotate(True)

# Render text
display.fill(0)
display.text("ESP32 OLED Test", 0, 0, 1)
display.text("Hello World!", 0, 25, 1)
display.show()
