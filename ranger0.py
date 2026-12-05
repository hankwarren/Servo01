import time
from gpiozero import DigitalOutputDevice, DigitalInputDevice

SIG_PIN = 5:w

def get_distance_cm():
    # 1. Send a 10-microsecond trigger pulse
    trig = DigitalOutputDevice(SIG_PIN)
    trig.off()
    time.sleep(0.000002)  # 2 µs settle
    trig.on()
    time.sleep(0.000010)  # 10 µs trigger pulse
    trig.off()
    trig.close()          # Release pin so it can become an input

    # 2. Listen for the echo pulse on the same pin
    echo = DigitalInputDevice(SIG_PIN)
    
    # Wait for echo pin to go HIGH (with timeout)
    timeout = time.monotonic() + 0.05
    while not echo.value:
        if time.monotonic() > timeout:
            echo.close()
            return None

    pulse_start = time.monotonic()

    # Wait for echo pin to go LOW (with timeout)
    timeout = time.monotonic() + 0.05
    while echo.value:
        if time.monotonic() > timeout:
            echo.close()
            return None

    pulse_end = time.monotonic()
    echo.close()

    # 3. Calculate distance (speed of sound = 34300 cm/s, divided by 2 for round trip)
    pulse_duration = pulse_end - pulse_start
    distance_cm = (pulse_duration * 34300) / 2
    return round(distance_cm, 1)

try:
    while True:
        dist = get_distance_cm()
        if dist is not None and 2 <= dist <= 350:
            print(f"Distance: {dist} cm")
        else:
            print("Out of range")
        time.sleep(0.5)
except KeyboardInterrupt:
    print("Stopped")