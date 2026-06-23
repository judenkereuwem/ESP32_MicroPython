from machine import Pin
from utime import sleep

# Define your LED pins (replace 0 and 1 with your specific GPIO numbers)
led1 = Pin(2, Pin.OUT)

while True:
    # Turn LED1 on, turn LED2 off
    led1.value(1)
    sleep(1) # Wait for 1 second
    
    # Turn LED1 off, turn LED2 on
    led1.value(0)
    sleep(1) # Wait for 1 second
