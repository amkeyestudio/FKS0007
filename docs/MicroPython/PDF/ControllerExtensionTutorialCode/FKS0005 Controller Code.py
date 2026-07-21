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
