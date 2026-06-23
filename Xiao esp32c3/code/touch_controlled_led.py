from machine import Pin, PWM
from time import sleep

led = PWM(Pin(2))
led.freq(1000) 

touch_sensor = Pin(7, Pin.IN)

brightness_percent = 0
duty_value = int((brightness_percent / 100) * 65535)
led.duty_u16(duty_value)

while True:

    if touch_sensor.value() == 1 and brightness_percent == 0:
        brightness_percent = 25
        duty_value = int((brightness_percent / 100) * 65535)
        led.duty_u16(duty_value)
        
    elif touch_sensor.value() == 1 and brightness_percent == 25:
        brightness_percent = 60
        duty_value = int((brightness_percent / 100) * 65535)
        led.duty_u16(duty_value)
        
    elif touch_sensor.value() == 1 and brightness_percent == 60:
        brightness_percent = 100
        duty_value = int((brightness_percent / 100) * 65535)
        led.duty_u16(duty_value)
        
    elif touch_sensor.value() == 1 and brightness_percent == 100:
        brightness_percent = 0
        duty_value = int((brightness_percent / 100) * 65535)
        led.duty_u16(duty_value)
        
    print(brightness_percent) 
    sleep(0.2)
