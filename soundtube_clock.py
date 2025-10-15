#!/usr/bin/env python3

import datetime as _dt
import time
from contextlib import suppress

import RPi.GPIO as GPIO


SERVO_PIN = 18  # BCM numbering
PWM_FREQUENCY = 50  # 50Hz for most hobby servos
REST_ANGLE = 90
ACTIVE_ANGLE = 180
DUTY_CYCLE_MIN = 2.5  # tune these if the servo jitters
DUTY_CYCLE_MAX = 12.5


def _angle_to_duty(angle: float) -> float:
    """Map servo angle [0, 180] to PWM duty cycle."""
    span = DUTY_CYCLE_MAX - DUTY_CYCLE_MIN
    return DUTY_CYCLE_MIN + span * (angle / 180.0)


def _pulse_angle(pwm: GPIO.PWM, angle: float, hold: float = 0.5) -> None:
    """Drive servo to a given angle, pause, then release power."""
    duty = _angle_to_duty(angle)
    pwm.ChangeDutyCycle(duty)
    time.sleep(hold)
    pwm.ChangeDutyCycle(0)  # let servo relax


def rotate_sound_tube(pwm: GPIO.PWM) -> None:
    """Sweep to active angle and back to rest."""
    _pulse_angle(pwm, ACTIVE_ANGLE)
    time.sleep(1.0)
    _pulse_angle(pwm, REST_ANGLE)


def main() -> None:
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(SERVO_PIN, GPIO.OUT)
    pwm = GPIO.PWM(SERVO_PIN, PWM_FREQUENCY)
    pwm.start(0)

    try:
        last_hour = None
        while True:
            now = _dt.datetime.now()
            if now.minute == 0 and now.second < 5 and now.hour != last_hour:
                rotate_sound_tube(pwm)
                last_hour = now.hour
            elif now.minute != 0:
                last_hour = None
            time.sleep(0.5)
    except KeyboardInterrupt:
        pass
    finally:
        with suppress(Exception):
            pwm.stop()
        GPIO.cleanup()


if __name__ == "__main__":
    main()
