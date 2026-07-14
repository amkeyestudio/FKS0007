```python
from microbit import *
from keyes_MiniCar import *   # Import smart car control library
import radio
import music

minicar = MiniCar()           # Create car control object

radio.on()                     # Turn on radio reception
radio.config(channel=7)       # Set channel, must be consistent with the remote control end

speed_value = 0               # Current motor speed (0~255)

# Initialize with red lights on
minicar.left_red(0)
minicar.right_red(0)

# Set the pin connected to the servo and set the initial angle to 75 degrees (initial/closed state)
minicar.servo(pin2)
minicar.angle(75)

while True:
    msg = radio.receive()     # Receive command string from remote control
    if msg == "F":            # Forward
        minicar.Motor_L(1, speed_value)   # Left motor forward
        minicar.Motor_R(1, speed_value)   # Right motor forward
    elif msg == "B":          # Backward
        minicar.Motor_L(0, speed_value)   # Left motor reverse
        minicar.Motor_R(0, speed_value)   # Right motor reverse
    elif msg == "L":          # Turn left
        minicar.Motor_L(0, speed_value)   # Left motor reverse
        minicar.Motor_R(1, speed_value)   # Right motor forward
    elif msg == "R":          # Turn right
        minicar.Motor_L(1, speed_value)   # Left motor forward
        minicar.Motor_R(0, speed_value)   # Right motor reverse
    elif msg == "S":          # Stop
        minicar.Motor_stop()
    elif msg == "1":          # Speed gear 1 (20%), all LEDs off
        speed_value = 51
        minicar.led_off()                 # Turn off all colored LEDs
        minicar.left_red(0)				  # Set left RGB LED to red (0 means brightest, 255 means darkest)
        minicar.right_red(0)			  # Set right RGB LED to red
    elif msg == "2":          # Speed gear 2 (40%), only green LEDs on
        speed_value = 102
        minicar.led_off()
        minicar.left_green(0)
        minicar.right_green(0)
    elif msg == "3":          # Speed gear 3 (60%), only blue LEDs on
        speed_value = 153
        minicar.led_off()
        minicar.left_blue(0)
        minicar.right_blue(0)
    elif msg == "4":          # Speed gear 4 (80%), blue + green LEDs on (synthesizing cyan)
        speed_value = 205
        minicar.led_off()
        minicar.left_blue(0)
        minicar.right_blue(0)
        minicar.left_green(0)
        minicar.right_green(0)
    elif msg == "5":          # Speed gear 5 (100%), red + blue LEDs on (synthesizing purple)
        speed_value = 255
        minicar.led_off()
        minicar.left_red(0)
        minicar.right_red(0)
        minicar.left_blue(0)
        minicar.right_blue(0)
    elif msg == "x":          # Buzzer long beep (receiver plays note)
        music.play("C4:4")
        sleep(500)
    elif msg == "A":          # Servo opens to 130 degrees
        # Servo open 130 degrees
        minicar.angle(130)
        sleep(300)
    elif msg == "a":          # Servo closes to 75 degrees
        # Servo close 75 degrees
        minicar.angle(75)
        sleep(300)
