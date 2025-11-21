import RPi.GPIO as GPIO
import time
from sim800l import SIM800L

# Define the button pin
BUTTON_PIN = 18  # Change to your GPIO pin

# Initialize GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setup(BUTTON_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)

# Initialize SIM800L module
sim800l = SIM800L("/dev/serial0")
sim800l.setup()

def send_sms():
    phone_number = "+916302199648"  # Replace with recipient number
    message = "Button Pressed! Sending SMS from Raspberry Pi."
    response = sim800l.send_sms(phone_number, message)
    print("SMS Status:", response)

print("Waiting for button press...")

try:
    while True:
        if GPIO.input(BUTTON_PIN) == GPIO.LOW:
            print("Button Pressed! Sending SMS...")
            send_sms()
            time.sleep(1)  # Debounce delay

except KeyboardInterrupt:
    print("Exiting...")
    GPIO.cleanup()
