# Gamepad Control Car Extension

![FKS0007](./media/FKS0007.jpg)

## Download code file

<span style="color:red;font-size:25px;">Please note that you need to click here to download the code materials for the extension tutorial!!</span>

[Click to download](./ControllerExtensionTutorialCode.zip)



## Assemble

![image-20260722103621752](./media/image-20260722103621752.png)

![image-20260722103629355](./media/image-20260722103629355.png)



![image-20260722103638398](./media/image-20260722103638398.png)

## 1. Extension Introduction

This project will use the Micro:bit's wireless function to control a Micro:bit smart car via a Micro:bit remote control gamepad, achieving: forward, backward, left turn, right turn, RGB LED control, and servo gripper control.

## 2. Required List

| Name                                          | Quantity |
| :-------------------------------------------- | :------: |
| Micro:bit Wireless Remote Control Gamepad (contact customer service to purchase) |    1     |
| Micro:bit Smart Car                           |    1     |
| Micro:bit V2 Development Board (contact customer service to purchase)   |    2     |
| USB Data Cable (included with car kit)        |    1     |
| AAA Batteries (prepare yourself)              | Several  |

## 3. Gamepad Code

<span style="color:red;font-size:25Px;">The basic courses for the gamepad and car will not be repeated in this tutorial. If you have any questions, please refer to the basic tutorials for the corresponding kits.</span>

```python
from microbit import *
import radio

radio.on()                # Turn on the radio
radio.config(channel=7)   # Set the channel (0-83), sender and receiver must be consistent

# Set pins 13, 14, 15, 16 as internal pull-up inputs for reading button states (low when pressed)
pin13.set_pull(pin13.PULL_UP)
pin14.set_pull(pin14.PULL_UP)
pin15.set_pull(pin15.PULL_UP)
pin16.set_pull(pin16.PULL_UP)

# --- Global state variables ---
servo_state = False       # Servo state flag, False/True corresponds to different servo commands
speed_state = 0           # Speed gear switching counter, +1 for each press, for cycling 0~4
currentCmd = "0"          # Current one-time command to send (e.g., servo, speed, buzzer), used for sending in the main loop
lastCmd = "0"             # Last command sent (not actually used in this program, variable retained)
moveCmd = "S"             # Current movement direction command, 'F' forward / 'B' backward / 'L' left / 'R' right / 'S' stop
lastMoveCmd = ""          # Last movement command sent, used to avoid sending the same command repeatedly

def cat_control():
    """Reads the joystick (analog input pins 1 and 2) and generates movement direction commands"""
    global moveCmd
    x = pin2.read_analog()   # Joystick X-axis, range 0~1023, midpoint approx 500
    y = pin1.read_analog()   # Joystick Y-axis
    # Use thresholds 400 and 600 to determine direction, dead zone in the middle to prevent jitter
    if x > 600 and (400 < y < 600):
        moveCmd = "R"        # Right
    elif x < 400 and (400 < y < 600):
        moveCmd = "L"        # Left
    elif y > 600 and (400 < x < 600):
        moveCmd = "B"        # Backward
    elif y < 400 and (400 < x < 600):
        moveCmd = "F"        # Forward
    else :
        moveCmd = "S"        # Stop

def servo_control():
    """Detects pin 15 button, switches servo state and generates corresponding commands ('A' or 'a')"""
    global currentCmd
    global servo_state
    if pin15.read_digital() == 0:   # Button pressed (low level)
        if servo_state:
            currentCmd = "A"
            servo_state = False
        else:
            currentCmd = "a"
            servo_state = True
        sleep(100)                   # Debounce delay

def speed_control():
    """Detects pin 13 button, cycles through 5 speed gears and generates commands '1'~'5'"""
    global currentCmd
    global speed_state
    if pin13.read_digital() == 0:    # Button pressed
        speed_flag = speed_state % 5 # Modulo to get current gear index 0~4
        speed_state += 1
        if speed_flag == 0:
            currentCmd = "1"
        elif speed_flag == 1:
            currentCmd = "2"
        elif speed_flag == 2:
            currentCmd = "3"
        elif speed_flag == 3:
            currentCmd = "4"
        elif speed_flag == 4:
            currentCmd = "5"
        sleep(100)                   # Debounce delay

def buzzer_control():
    """Detects pins 16, 14 buttons, generates buzzer control commands ('X' or 'x')"""
    global currentCmd
    if pin16.read_digital() == 0:    # Pin 16 button -> Command 'X'
        currentCmd = "X"
    if pin14.read_digital() == 0:    # Pin 14 button -> Command 'x' (if both pressed, the latter detected overwrites the former)
        currentCmd = "x"

# --- Main loop ---
while True:
    currentCmd = ""                  # Clear one-time command each round
    buzzer_control()                 # Check buzzer buttons
    speed_control()                  # Check speed switch button
    servo_control()                  # Check servo switch button
    cat_control()                    # Read joystick and update movement command
    
    # Send movement command only when it changes, to avoid sending the same command repeatedly
    if moveCmd != lastMoveCmd:
        radio.send(moveCmd)
        lastMoveCmd = moveCmd

    # If there is a one-time command this round (not empty), send it via radio
    if currentCmd != "":
        radio.send(currentCmd)

    sleep(300)                       # Main loop interval, controls sending frequency
    
```

## 4. Car Code

<span style="color:red;font-size:25Px;">The basic courses for the handle and the car will not be repeated in this tutorial. If you have any questions, please refer to the basic tutorials for the corresponding kits.</span>

**Before uploading the code, add the mini car library file to the Microbit development board!!**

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
    elif msg == "X":          # Buzzer long beep (receiver plays note)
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

```



## 5. Code Result

   Upload the code to the Micro:bit development boards of the car and the handle respectively. Turn on the power switches of the car and the handle, and wait for the Micro:bit to automatically connect wirelessly. Then you can control the car with the handle.

The specific control method is shown in the figure below:

![M66](./media/M66.jpg)
