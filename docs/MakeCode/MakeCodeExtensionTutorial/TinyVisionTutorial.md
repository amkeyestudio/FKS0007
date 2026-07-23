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

This tutorial aims to deeply analyze how to utilize the Micro:bit mainboard paired with an AI camera expansion module to build an intelligent car system with visual perception capabilities. We will progressively master programming logic and hardware collaboration techniques, from basic color recognition to complex dynamic tracking, through four core experimental projects. Specific learning objectives include:

**Color Interactive Control**: Implement real-time color recognition control of the car's RGB LED lights based on TinyVision, so that the car lights can respond according to the recognized color (e.g., RGB LED lights up red when red is recognized).

**QR Code Music Interaction**: Trigger the buzzer to play musical scales (Do, Re, Mi, Fa, Sol, La, Si) by parsing QR codes with different content, establishing a connection between visual encoding and auditory feedback.

**Smart Face Tracking**: Use computer vision algorithms to detect human face positions and drive the car's motors to correct its trajectory in real-time, achieving automatic tracking.

**Arrow Card Navigation**: Recognize arrow cards or symbols indicating specific directions and convert them into car movement commands (forward, backward, turn, etc.) to achieve non-contact remote driving.

## 2. Required List

| Name                                       | Quantity |
| :----------------------------------------- | :------: |
| TinyVision AI Camera Expansion Pack (contact customer service to purchase) |    1     |
| Micro:bit Smart Car                          |    1     |
| Micro:bit V2 Development Board (contact customer service to purchase)        |    1     |
| USB Data Cable (included in car kit)                  |    1     |
| AAA Batteries (self-prepared)                      |   Several    |

## 3. Wiring Diagram

![image-20260715155045237](./media/image-20260715155045237.png)

## 4. Color Recognition Control Car Lights

### 4.1 Introduction

The TinyVision AI camera identifies colors (red, green, blue, yellow), and then the Micro:bit car reads the recognition results from the TinyVision AI camera and sets the car's own RGB LED light color accordingly.

### 4.2 Building the Code

① Add the car library file and the TinyVision library file.

**Car library file:** `https://github.com/keyestudio2019/MiniCar`

**TinyVision library file:** `https://github.com/keyestudio2019/TinyVision.git`

② In the `TinyVision` library, add the initialization of the AI camera module pins, keeping them at default; then find the set mode module and set the mode to `Color`; then in the `MiniCar` library, find the `LED OFF` module (to prevent the previous code from having lights on); put all these code modules into `on start`.

③ Use conditional blocks to determine the color recognized by the AI and then control the corresponding RGB LED to light up.

**Complete Code:**

![microbit-screenshot](./media/microbit-screenshot.png)

### 4.3 Code Results

Compile and download the code to the Micro:bit. Then, in a well-lit environment, use color cards for the AI camera to recognize. We will see that the Micro:bit car's RGB LED lights will change according to the recognized color. When none of the four colors (red, green, blue, yellow) are recognized, the RGB LED will turn off.

## 5. QR Code Control Buzzer

### 5.1 Introduction

The TinyVision AI camera recognizes QR codes, and then the Micro:bit car reads the recognition results from the TinyVision AI camera and plays corresponding sounds based on the QR code content.

You need to prepare 7 QR codes yourself, with content being Do, Re, Mi, Fa, Sol, La, Si. You can generate QR codes using the webpage linked below.

[QRCode Monkey - The free QR Code Generator to create custom QR Codes with Logo](https://www.qrcode-monkey.com/#text)

### 5.2 Building the Code

① Add the car library file and the TinyVision library file.

**Car library file:** `https://github.com/keyestudio2019/MiniCar`

**TinyVision library file:** `https://github.com/keyestudio2019/TinyVision.git`

② In the `TinyVision` library, add the initialization of the AI camera module pins, keeping them at default; then find the set mode module and set the mode to `QR`; put all these code modules into `on start`.

③ Use conditional blocks to determine the QR code content recognized by the AI and then control the buzzer to play the corresponding sound.

<span style="color:red;">Please note that you need to prepare the QR codes yourself. Refer to the TinyVision tutorial for QR code generation!</span>

**Complete Code:**

![microbit-screenshot1](./media/microbit-screenshot1.png)

### 5.3 Code Results

Compile and download the code to the Micro:bit. Then, in a well-lit environment, use QR codes for the AI camera to recognize. We will hear the Micro:bit play sounds corresponding to the QR code.

## 6. Automatic Doorbell

### 6.1 Introduction

The TinyVision AI camera recognizes faces, and then the Micro:bit car reads the face recognition results from the TinyVision AI camera. If a face is detected, the buzzer plays a doorbell sound and displays the face of the person outside on the screen so that people inside the room can check if they know the visitor.

### 6.2 Building the Code

① Add the car library file and the TinyVision library file.

**Car library file:** `https://github.com/keyestudio2019/MiniCar`

**TinyVision library file:** `https://github.com/keyestudio2019/TinyVision.git`

② In the `TinyVision` library, add the initialization of the AI camera module pins, keeping them at default; then find the set mode module and set the mode to `Face`; put all these code modules into `on start`.

③ Use conditional blocks to determine if the AI has recognized a face and then control the buzzer to play the doorbell sound.

**Complete Code:**

![microbit-screenshot2](./media/microbit-screenshot2.png)

### 6.3 Code Results

Compile and download the code to the Micro:bit. Then, in a well-lit environment, when the AI camera recognizes a face, the Micro:bit's onboard buzzer will play a doorbell sound and display it on the screen. We will hear the Micro:bit play sounds corresponding to the QR code.

## 7. Card Recognition Control Car Movement

### 7.1 Introduction

The TinyVision AI camera recognizes cards, and then the Micro:bit car reads the card recognition results from the TinyVision AI camera. The car then performs corresponding actions based on the card results.

### 7.2 Building the Code

① Add the car library file and the TinyVision library file.

**Car library file:** `https://github.com/keyestudio2019/MiniCar`

**TinyVision library file:** `https://github.com/keyestudio2019/TinyVision.git`

② In the `TinyVision` library, add the initialization of the AI camera module pins, keeping them at default; then find the set mode module and set the mode to `Card`; put all these code modules into `on start`.

③ Use conditional blocks to determine the card content recognized by the AI and then control the car's movement.

- If a "forward" card is recognized: Call the car's forward function, setting both left and right motors to rotate forward.
- If a "U-turn" card is recognized: Call the car's backward function, setting both left and right motors to rotate backward.
- If a "turn left" card is recognized: Call the turn left function, with the left wheel stopped/reversed and the right wheel rotating forward.

-   Identified - Right Turn Card: Call the right turn function, right wheel stops/reverses, left wheel rotates forward.

**Complete Code:**

![](./media/microbit-screenshot3.png)

### 7.3 Code Results

Program and download the code to the Micro:bit. Then, in a normal bright environment, use the cards for the AI camera to recognize, and we will see the Microbit car move according to the card content.

## FAQ

1.  If the TinyVision module screen flickers or the car keeps resetting and cannot work normally:

    Solution: Check if the battery level is low or the battery quality is poor. The power supply may no longer be sufficient for both the car and the TinyVision module.