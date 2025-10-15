# Soundtube Clock Agent Notes

- Raspberry Pi drives a 180° servo every hour, rotating a breather-tube so it plays a new sound on each strike.
- GPIO 18 (BCM) powers the servo through a 5V rail and shares ground with the Pi; the signal is driven using 50 Hz PWM.
- Each top-of-the-hour tick triggers a sweep to 180°, dwells briefly, then returns to a 90° rest so the tube resets for the next cycle.
- Timing loop polls once per half-second and debounces repeating triggers by tracking `last_hour`.
- Servo travel uses a basic linear mapping between 0–180° and the duty-cycle range your hardware responds to; tweak constants if the servo chatters or misses angles.
