import RPi.GPIO as GPIO
import I2C_LCD_driver
import time
from sim800l import SIM800L

lcd = I2C_LCD_driver.I2C_LCD()

# Define the button pin
buzzer = 18  # Change to your GPIO pin
Trig = 23
Echo = 24

in1 = 20
in2 = 21

# Initialize GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)
GPIO.setup(buzzer, GPIO.OUT)
GPIO.setup(Trig,GPIO.OUT)
GPIO.setup(in1,GPIO.OUT)
GPIO.setup(in2,GPIO.OUT)
GPIO.setup(Echo,GPIO.IN)

GPIO.output(in1,False)
GPIO.output(in2,False)

def get_distance():
    GPIO.output(Trig,False)
    time.sleep(1)
    GPIO.output(Trig,True)
    time.sleep(0.01)
    GPIO.output(Trig,False)

    while GPIO.input(Echo) == False:
        start_time = time.time()

    while GPIO.input(Echo) == True:
        stop_time = time.time()

    duration = stop_time - start_time
    distance = (duration*34300)/2
    print("Distance: "+str(distance)+" cm")
    return distance


l1_st=0
l2_st=0
l3_st=0

GPIO.output(buzzer,True)

lcd.lcd_clear()
lcd.lcd_string_at("    WELCOME",0, 1)
time.sleep(5)
GPIO.output(buzzer,False)

lcd.lcd_clear()
lcd.lcd_string_at("SIM800L Init....",0, 1)
time.sleep(2)

# Initialize SIM800L module
sim800l = SIM800L("/dev/serial0")
sim800l.setup()

def Open(delay):
    GPIO.output(in1,True)
    GPIO.output(in2,False)
    time.sleep(delay)
    GPIO.output(in1,False)
    GPIO.output(in2,False)

def Close(delay):
    GPIO.output(in1,False)
    GPIO.output(in2,True)
    time.sleep(delay)
    GPIO.output(in1,False)
    GPIO.output(in2,False)


def send_sms(message):
    lcd.lcd_clear()
    lcd.lcd_string_at("Sending SMS......",0,1)
    phone_number = "+919704900473"  # Replace with recipient number
    response = sim800l.send_sms(phone_number, message)
    lcd.lcd_string_at("SMS status:"+response,0,2)
    print("SMS Status:", response)

try:
    while True:
        level = get_distance()
        lcd.lcd_clear()
        lcd.lcd_string_at(f"Distance:{level:.2f}",0,1)
        
        
        if level<10:
            print("Ready to Over Flow Detection ")
            lcd.lcd_string_at("Water Level:HIGH  ",0,2)
            time.sleep(1)
            if l3_st == 0:
                GPIO.output(buzzer,True)
                l3_st=1
                l2_st=0
                l1_st=0
                send_sms("Alert SMS:High Water Level detected")
                GPIO.output(buzzer,False)
                Open(3)
            time.sleep(1)  # Debounce delay
        if level>10 and level<20:
            print("Medium Water Level")
            lcd.lcd_string_at("Water Level:Medium",0,2)
            time.sleep(1)
            if l2_st == 0:
                GPIO.output(buzzer,True)
                l3_st=0 
                l2_st=1
                l1_st=0
                send_sms("Alert SMS:Medium Water Level detected")
                GPIO.output(buzzer,False)
            time.sleep(1)  # Debounce delay
        if level>20:
            print("Low water Level ")
            lcd.lcd_string_at("Water Level:LOW ",0,2)
            time.sleep(1)
            if l1_st == 0:
                GPIO.output(buzzer,True)
                l3_st=0
                l2_st=0
                l1_st=1
                send_sms("Alert SMS:Low Water Level detected")
                GPIO.output(buzzer,False)
                Close(3)
            time.sleep(1)  # Debounce delay
        time.sleep(2)
        
            

except KeyboardInterrupt:
    print("Exiting...")
    GPIO.cleanup()
