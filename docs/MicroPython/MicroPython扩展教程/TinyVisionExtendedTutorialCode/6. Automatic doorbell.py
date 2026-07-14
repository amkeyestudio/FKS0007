```python
from microbit import *
from aicam import AiCam     # Import AI camera library
import music

ai = AiCam()                # Create an AI camera object

# Initialize the AI camera, set communication pins and baud rate
ai.begin(
    tx=pin2,                # Use micro:bit's pin2 as the transmit pin
    rx=pin8,                # Use pin8 as the receive pin
    baud=9600               # Communication baud rate 9600
)

# Set AI camera mode to face detection mode
ai.setMode(AiCam.FACE)

while True:
    ai.readData()                 # Read a frame of detection data from the camera
    face = ai.faceDetected()      # Check if a face is detected, returns boolean True/False
    if face :                     # If a face is detected
        music.play("C4:4")        # Play note C4 as a prompt sound
    sleep(30)                     # Short delay to control loop frequency

