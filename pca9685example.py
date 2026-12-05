import time
from adafruit_servokit import ServoKit

# Initialize the 16-channel PCA9685 driver on default address 0x40
kit = ServoKit(channels=16)

# Optional: Adjust pulse width range if your servo doesn't reach full 0-180 degrees
# kit.servo[0].set_pulse_width_range(500, 2500)

print("Moving servo on channel 0...")

try:
    while True:
        # Move to 0 degrees
        kit.servo[0].angle = 0
        kit.servo[1].angle = 0
        time.sleep(2)

        # Move to 90 degrees (center)
        kit.servo[0].angle = 90
        kit.servo[1].angle = 90
        time.sleep(2)

        # Move to 180 degrees
        kit.servo[0].angle = 180
        kit.servo[1].angle = 180
        time.sleep(2)

except KeyboardInterrupt:
    # Relax the servo when exiting the script
    kit.servo[0].angle = None
    print("Program stopped.")