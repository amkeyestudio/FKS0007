# TinyVision AI Camera Expansion Tutorial



## Download code file

<span style="color:red;font-size:25px;">Please note that you need to click here to download the code materials for the extension tutorial!!</span>

[Click to download](./TinyVisionExtendedTutorialCode.zip)

## Assemble

![85e334e50948a93834d5027bcbcf4c98](./media/85e334e50948a93834d5027bcbcf4c98.jpg)

![c7e3d391c607e3a9b05adf9148c63d97](./media/c7e3d391c607e3a9b05adf9148c63d97.jpg)

![8ad4d765dfcc537f679f0863e70d70f6](./media/8ad4d765dfcc537f679f0863e70d70f6.jpg)

![8e617f66219d473219f1a424f5233fcc](./media/8e617f66219d473219f1a424f5233fcc.JPG)

## 1. Overview

This tutorial aims to deeply analyze how to utilize the Micro:bit mainboard paired with an AI camera expansion module to build a smart car system with visual perception capabilities. Through four core experimental projects, we will gradually master the programming logic and hardware collaboration techniques, from basic color recognition to complex dynamic tracking. Specific learning objectives include:

**Color Interactive Control**: Implement real-time color recognition control of the car's RGB LED lights based on TinyVision, so that the car lights can respond according to the recognized color (e.g., when red is recognized, the RGB LED lights up red).

**QR Code Music Interaction**: Trigger the buzzer to play musical scales (Do, Re, Mi, Fa, Sol, La, Si) by parsing QR codes with different content, establishing a connection between visual encoding and auditory feedback.

**Smart Face Tracking**: Use computer vision algorithms to detect human face positions and drive the car motors to correct the trajectory in real-time, achieving automatic tracking.

**Arrow Card Navigation**: Recognize arrow cards or symbols indicating specific directions and convert them into car movement commands (forward, backward, turn, etc.) to achieve non-contact remote driving.

## 2. Required List

| Name                                       | Quantity |
| :----------------------------------------- | :--: |
| TinyVision AI Camera Expansion Pack (contact customer service to purchase) |  1   |
| Micro:bit Smart Car                          |  1   |
| Micro:bit V2 Development Board (contact customer service to purchase)        |  1   |
| USB data cable (included with car kit)                  |  1   |
| AAA batteries (prepare your own)                      | Several |

## 3. Wiring Diagram

![image-20260715155045237](./media/image-20260715155045237.png)

## 4. Color Recognition Control Car Lights

### 4.1 Introduction

The TinyVision AI camera recognizes colors (red, green, blue, yellow), and then the Micro:bit car reads the recognition results from the TinyVision AI camera and changes the color of the car's RGB LED lights accordingly.

### 4.2 Code

**Before uploading the code, you need to upload the Mini Car library file and the TinyVision library file to the Micro:bit development board!**

```python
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
```

### 4.3 Code Results

Compile and download the code to the Micro:bit. Then, in a normally lit environment, use color cards for the AI camera to recognize. We will see the Micro:bit car's RGB LED lights change according to the recognized color. When red, green, blue, or yellow are not recognized, the RGB LED will turn off.

## 5. QR Code Control Buzzer

### 5.1 Introduction

The TinyVision AI camera recognizes QR codes, and then the Micro:bit car reads the recognition results from the TinyVision AI camera and plays corresponding sounds based on the QR code content.

You need to prepare 7 QR codes yourself, with content "Do", "Re", "Mi", "Fa", "Sol", "La", "Si". You can generate QR codes using the webpage linked below.

[QRCode Monkey - The free QR Code Generator to create custom QR Codes with Logo](https://www.qrcode-monkey.com/#text)

### 5.2 Code

**Before uploading the code, you need to upload the TinyVision library file to the Micro:bit development board!**

```python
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
```

### 5.3 Code Result

Compile and download the code to the Micro:bit. Then, in a normally bright environment, use a QR code for the AI camera to recognize. We will then hear the Micro:bit emit the corresponding QR code sound.



## 6. Automatic Doorbell

### 6.1 Introduction

The TinyVision AI camera recognizes faces. The Micro:bit car then reads the face recognition results from the TinyVision AI camera. If a face is detected, the buzzer will play a doorbell sound and the screen will display the face of the person outside, allowing those inside the room to check if they are familiar with the visitor.

### 6.2 Code

**Before uploading the code, you need to upload the TinyVision library file to the Micro:bit development board!**

```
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
    
```



### 6.3 Code Result

Compile and download the code to the Micro:bit. Then, in a normally bright environment, when the AI camera recognizes a face, the Micro:bit's onboard buzzer will emit a doorbell sound and it will be displayed on the screen.

## 7. Card Recognition to Control Car Movement

### 7.1 Introduction

The TinyVision AI camera recognizes cards. The Micro:bit car then reads the card recognition results from the TinyVision AI camera, and the car performs corresponding actions based on the card content.

### 7.2 Building the Code

**Before uploading the code, you need to upload the Mini Car library file and the TinyVision library file to the Micro:bit development board!**

```python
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
```

### 7.3 Code Result

Compile and download the code to the Micro:bit. Then, in a normally bright environment, use cards for the AI camera to recognize, and we will see the Micro:bit car move according to the card content.



## FQA

1. If the TinyVision module screen flickers or the car keeps resetting and cannot work properly:

   **Solution:** Check if the battery level is low or if the battery quality is poor. The power supply may no longer be sufficient for the car + TinyVision module.

2. If the car has no functionality after uploading the code, you can check if uploading the code overwrote the libraries in the Micro:bit. If so, you need to re-upload the library files and then upload the code.
