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

This project will use the Micro:bit's wireless function to control the Micro:bit smart car via a Micro:bit remote control gamepad, achieving: forward, backward, left turn, right turn, RGB LED control, and servo gripper control.

## 2. Required List

| Name                                          | Quantity |
| :-------------------------------------------- | :------: |
| Micro:bit Wireless Remote Control Gamepad (contact customer service to purchase) |    1     |
| Micro:bit Smart Car                           |    1     |
| Micro:bit V2 Development Board (contact customer service to purchase) |    2     |
| USB Data Cable (included in car kit)          |    1     |
| AAA Batteries (prepare yourself)              | Several  |

## 3. Building the Gamepad Program

<span style="color:red;font-size:25Px;">The basic courses for the gamepad and the car will not be repeated in this tutorial. If you have any questions, please review the basic tutorials for the corresponding kits.</span>

Gamepad basic tutorial link: [Click the link to jump to the gamepad basic tutorial page](https://docs.keyestudio.com/projects/FKS0005/en/latest/)

Gamepad MakeCode extension library link: https://github.com/keyestudio2019/KEYES-Smart-Gamepad-master.git

① Define global variables, initialize wireless communication function, and display a heart pattern on the LED matrix.

![M1](./media/M1.png)



② Add control functions for each feature. Using functions to separate control code makes it easier to manage; use conditional code to check if the character to be sent is the same as the one previously sent, and if so, do not send it again. Finally, delay for 100ms.

![M2](./media/M2.png)



③ Add corresponding control code in the car driving control function. First, read the X and Y values of the joystick, then judge how the car should drive based on the X and Y values (forward, backward, left turn, right turn).

![M3](./media/M3.png)



④ Add corresponding code in the servo control function. First, check if button C is pressed. If it is, then check if the variable "servo_state" is equal to 0. If it is equal to 0, send the character "A" and then set the variable to 1. The next time button C is pressed, the code in "else" will be executed, and then the variable will be set to 0. This loop allows one button to control the opening and closing actions of the servo.

![M4](./media/M4.png)



⑤ Add corresponding code in the motor control function. The logic is similar to the servo function, but the variable being judged becomes the remainder of a numerical value. When the button is pressed, the variable "speed_state" increments by 1, changing from 0 to 1. Then, the variable is modulo 5 (the modulo operation calculates the remainder when one number is divided by another). Each time the integer increments by one and is then modulo 5, the remainder will loop between 0-4.

![M5](./media/M5.png)



⑥ Add corresponding code in the buzzer control function. Check if buttons D and F are pressed, and if so, send the corresponding characters.

![M6](./media/M6.png)



------------------------

**Code：**

![M7](./media/M7.png)



## 4. Building the Car Program

<span style="color:red;font-size:25Px;">The basic courses for the gamepad and the car will not be repeated in this tutorial. If you have any questions, please review the basic tutorials for the corresponding kits.</span>

**Car MakeCode extension library link:** `https://github.com/keyestudio2019/MiniCar`

① Set the wireless communication group and wireless transmission power, display a heart pattern, set the servo to the open state, set the speed to gear 1 with the red light on, and set the volume to 255.

② Set up the wireless reception code, assign the received string to the variable "value", and call the car control function, servo control function, speed control function, and buzzer control function.

③ In the car control function, add conditional code that matches the characters sent by the gamepad to build the car's forward, backward, left turn, right turn, and stop control code, and set the speed to the variable "Set_Speed".

④ In the servo control function, add conditional code that matches the characters sent by the gamepad to control the opening and closing of the servo.

⑤ In the speed control function, add conditional code that matches the characters sent by the gamepad to control the speed variable to change to 5 gears (dividing 255 into 5 equal parts), and then use the RGB LED to indicate the current speed, with each speed gear matching a different LED color.

⑥ In the buzzer control function, add conditional code that matches the characters sent by the gamepad to control the buzzer to make sounds.

![M8](./media/M8.png)



## 5. Code Results

Upload the code to the Micro:bit development boards of the car and the gamepad respectively. Turn on the power switches of the car and the gamepad. After the Micro:bit automatically connects wirelessly, you can control the car with the gamepad.

The specific control method is shown in the figure below:

![M66](./media/M66.jpg)