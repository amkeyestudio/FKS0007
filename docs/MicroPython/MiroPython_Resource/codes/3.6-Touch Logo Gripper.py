from microbit import *
from keyes_MiniCar import MiniCar
import music

# Instantiate the car object
car = MiniCar()

# Global state variable
state = 0

# Initialization
# Servo defaults to 100 degrees
car.servo(pin2)
car.angle(100)
display.show(Image.HAPPY)
sleep(1000)
display.clear()

while True:
    # Listen for Logo touch event (micro:bit V2 only)
    if pin_logo.is_touched():
        if state == 0:
            state = 1
            # Turn to 100 degrees (open)
            car.angle(100)
        else:
            state = 0
            # Turn back to 50 degrees (close)
            car.angle(50)

        # Play a sound effect when toggling state
        # Note: micro:bit V1 has no built-in speaker, an external buzzer is required; V2 can play directly
        sleep(300)  # Wait for the servo to finish moving before playing to avoid stuttering

        try:
            # Play a cheerful sound effect (similar to MakeCode's happy)
            music.play(music.BA_DING, wait=True)
        except:
            pass  # If it's V1 or there's no speaker, ignore the error

        # Simple debounce: wait for the finger to leave the Logo
        while pin_logo.is_touched():
            sleep(50)

    sleep(20)  # Lower the main loop frequency to save CPU
