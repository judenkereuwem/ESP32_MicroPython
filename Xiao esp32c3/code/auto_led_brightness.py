import machine
import time

# Set up the LED pin for PWM
led_pin = machine.Pin(2, machine.Pin.OUT) # Use your specific GPIO pin number here
pwm_led = machine.PWM(led_pin)

# Set the frequency (usually 1000Hz is a good default)
pwm_led.freq(1000)

# Gradually increase and decrease brightness
while True:
    # Fade in
    for duty_cycle in range(0, 1023):
        pwm_led.duty(duty_cycle)
        time.sleep_ms(5)
    
    # Fade out
    for duty_cycle in range(1023, 0, -1):
        pwm_led.duty(duty_cycle)
        time.sleep_ms(5)
