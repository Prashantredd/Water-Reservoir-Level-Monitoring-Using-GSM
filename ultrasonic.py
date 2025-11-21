import RPi.GPIO as GPIO
import time

Trig = 23
Echo = 24

print("Welcome")
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)
GPIO.setup(Trig,GPIO.OUT)
GPIO.setup(Echo,GPIO.IN)


def get_distance():
    print("Wait....")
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


while True:
    get_distance()
