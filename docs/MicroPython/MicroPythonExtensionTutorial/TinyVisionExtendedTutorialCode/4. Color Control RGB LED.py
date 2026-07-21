from microbit import *
from keyes_MiniCar import *   # Import smart car control library
from aicam import AiCam       # Import AI camera library


ai = AiCam()                  # Create an AI camera object

minicar = MiniCar()           # Create a car control object

# Initialize AI camera, set communication pins and baud rate
ai.begin(
    tx=pin2,                  # Use micro:bit's pin2 as transmit pin
    rx=pin8,                  # Use pin8 as receive pin
    baud=9600                 # Communication baud rate 9600
)

# Set AI camera mode to color recognition mode
ai.setMode(AiCam.COLOR)


while True:
    ai.readData()             # Read a frame of recognition data from the camera
    color = ai.color()        # Get the currently recognized color string (e.g., "RED", "GREEN", etc.)
    if color == "RED":        # If red is recognized
        minicar.left_red(0)				  # Set left RGB LED to red (0 means brightest, 255 means darkest)
        minicar.right_red(0)			  # Set right RGB LED to red
    elif color == "GREEN":    # If green is recognized
        minicar.left_green(0)
        minicar.right_green(0)
    elif color == "BLUE":     # If blue is recognized
        minicar.left_blue(0)
        minicar.right_blue(0)
    elif color == "YELLOW":   # If yellow is recognized (requires both red + green)
        minicar.left_red(0)				  # Set left RGB LED to red (0 means brightest, 255 means darkest)
        minicar.right_red(0)
        minicar.left_green(0)
        minicar.right_green(0)
    else :                    # If no specified color is recognized or another color is recognized
        minicar.led_off()                 # Turn off all color LEDs
    sleep(30)                 # Short delay to control loop frequency
