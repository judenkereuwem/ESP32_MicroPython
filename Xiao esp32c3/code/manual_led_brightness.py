from machine import Pin, PWM
from time import sleep

# Initialize PWM on GP15 (change the pin number if you're using a different pin)
led = PWM(Pin(15))
led.freq(1000) # Set PWM frequency to 1000Hz

# Set target brightness (e.g., 50% brightness)
brightness_percent = 50 

# Convert the percentage to the 16-bit value (0 to 65535)
duty_value = int((brightness_percent / 100) * 65535)
led.duty_u16(duty_value)
