from microbit import *
from keyes_MiniCar import MiniCar

car = MiniCar()

# Global state variable
state = 0

# ==========================================
# Parameters (Same as MakeCode)
# ==========================================
driveSpeed = 70           # Forward/backward speed
forwardDuration = 500     # Forward duration (ms)
backwardDuration = 650    # Backward duration (ms)
gripperWait = 500         # Wait time for the servo to reach position (ms)

# Initialize the servo
car.servo(pin2)
car.angle(50)

# ==========================================
# Core Motor Functions (Fixed direction)
# ==========================================
def m1_forward(speed):
    car.set_pwm(1, 0)
    car.set_pwm(2, speed)

def m1_backward(speed):
    car.set_pwm(1, speed)
    car.set_pwm(2, 0)

def m1_stop():
    car.set_pwm(1, 0)
    car.set_pwm(2, 0)

def m2_forward(speed):
    car.set_pwm(3, speed)
    car.set_pwm(4, 0)

def m2_backward(speed):
    car.set_pwm(3, 0)
    car.set_pwm(4, speed)

def m2_stop():
    car.set_pwm(3, 0)
    car.set_pwm(4, 0)

# ==========================================
# Main Loop
# ==========================================
while True:
    # ---------- Button A: Auto Shoot ----------
    if button_a.is_pressed():
        # Open the gripper
        car.angle(100)
        sleep(gripperWait)

        # Move forward
        m1_forward(driveSpeed)
        m2_forward(driveSpeed)
        sleep(forwardDuration)
        m1_stop()
        m2_stop()
        sleep(200)

        # Close the gripper (shoot)
        car.angle(50)
        sleep(gripperWait)

        # Open the gripper again
        car.angle(100)
        sleep(gripperWait)

        # Move backward to the original position
        m1_backward(driveSpeed)
        m2_backward(driveSpeed)
        sleep(backwardDuration)
        m1_stop()
        m2_stop()
        sleep(200)

        # Wait for button release
        while button_a.is_pressed():
            sleep(50)

    # ---------- Button B: Toggle Gripper ----------
    if button_b.is_pressed():
        if state == 0:
            state = 1
            # Open (100 degrees)
            car.angle(100)
        else:
            state = 0
            # Close (50 degrees)
            car.angle(50)

        # Wait for button release
        while button_b.is_pressed():
            sleep(50)

    sleep(20)
