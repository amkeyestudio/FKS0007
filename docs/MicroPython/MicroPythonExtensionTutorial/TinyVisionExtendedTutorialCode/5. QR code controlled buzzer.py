from microbit import *
from aicam import AiCam     # Import AI camera library
import music

ai = AiCam()                # Create an AI camera object

# Initialize AI camera, set communication pins and baud rate
ai.begin(
    tx=pin2,                # Use micro:bit's pin2 as transmit pin
    rx=pin8,                # Use pin8 as receive pin
    baud=9600               # Communication baud rate 9600
)

# Set AI camera mode to QR code recognition mode
ai.setMode(AiCam.QR)

while True:
    ai.readData()           # Read a frame of recognition data from the camera
    qr = ai.qr()            # Get the content of the currently recognized QR code (string)
    if qr == "Do":          # If "Do" is recognized -> Play note C4 (do)
        music.play("C4:4")
    elif qr == "Re":        # If "Re" is recognized -> Play note D4 (re)
        music.play("D4:4")
    elif qr == "Mi":        # If "Mi" is recognized -> Play note E4 (mi)
        music.play("E4:4")
    elif qr == "Fa":        # If "Fa" is recognized -> Play note F4 (fa)
        music.play("F4:4")
    elif qr == "Sol":       # If "Sol" is recognized -> Play note G4 (sol)
        music.play("G4:4")
    elif qr == "La":        # If "La" is recognized -> Play note A4 (la)
        music.play("A4:4")
    elif qr == "Si":        # If "Si" is recognized -> Play note B4 (si)
        music.play("B4:4")
    sleep(30)               # Short delay to control loop frequency
