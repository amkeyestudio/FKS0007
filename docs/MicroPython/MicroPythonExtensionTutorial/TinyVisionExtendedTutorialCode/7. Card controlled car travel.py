from microbit import *
from keyes_MiniCar import *   # Import smart car control library
from aicam import AiCam       # Import AI camera library
import music

ai = AiCam()                  # Create an AI camera object
minicar = MiniCar()           # Create a car control object

# Initialize the AI camera, set communication pins and baud rate
ai.begin(
    tx=pin2,                  # Use micro:bit's pin2 as the transmit pin
    rx=pin8,                  # Use pin8 as the receive pin
    baud=9600                 # Communication baud rate 9600
)

# Set AI camera mode to card recognition mode
ai.setMode(AiCam.CARD)

while True:
    ai.readData()             # Read a frame of recognition data from the camera
    card = ai.card()          # Get the identified card string (e.g., "STRAIGHT", "LEFT", etc.)
    if card == "STRAIGHT":    # If a straight card is recognized -> car moves forward
        minicar.Motor_L(1, 70)   # Left motor forward
        minicar.Motor_R(1, 70)   # Right motor forward
    elif card == "UTURN":     # If a U-turn card is recognized -> car moves backward
        minicar.Motor_L(0, 70)   # Left motor reverse
        minicar.Motor_R(0, 70)   # Right motor reverse
    elif card == "LEFT":      # If a left turn card is recognized -> car turns left
        minicar.Motor_L(0, 70)   # Left motor reverse
        minicar.Motor_R(1, 70)   # Right motor forward
    elif card == "RIGHT":     # If a right turn card is recognized -> car turns right
        minicar.Motor_L(1, 70)   # Left motor forward
        minicar.Motor_R(0, 70)   # Right motor reverse
    else:                     # If no known card is recognized -> stop
        minicar.Motor_stop()
    sleep(30)                 # Short delay to control loop frequency
