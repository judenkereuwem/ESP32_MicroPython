from machine import Pin
import time

# Initialize the signal pin as an input
touch_sensor = Pin(7, Pin.IN)

while True:
    if touch_sensor.value() == 1: # Or 0, depending on the sensor's default logic
        print("Sensor Touched!")
    else:
        print("Not touched")
        
    time.sleep(0.5)
