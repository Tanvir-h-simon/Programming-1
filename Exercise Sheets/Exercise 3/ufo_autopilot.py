# Exercise_6

import math
import time

def takeoff_circular(sim, x: float, y: float, z: float):
    """
    sim: UFO simulator object
    x: Destination's x-coordinate
    y: Destination's y-coordinate
    z: Desired altitude
    """
    # Calculate the direction towards the destination (counter-clockwise from the x-axis)
    # atan2 handles all four quadrants and never divides by zero
    dx = x - sim.get_x() # Δx = x2 - x1
    dy = y - sim.get_y() # Δy = y2 - y1

    angle_rad = math.atan2(dy, dx)
    angle_deg = math.degrees(angle_rad) % 360 # Convert to 0..360 degrees

    sim.set_d(angle_deg) # Set the direction of the UFO

    # Start moving forward with a small velocity
    v = 2 # Velocity
    sim.request_delta_v(v)

    # Gradually change the inclination from 89 to 0
    for di in range(89, -1, -1):
        sim.set_i(di)

        time.sleep(0.01 * (z / 10) * (2 / v)) # At z = 10 and v = 2, waiting time is 0.01 seconds.

    # Stop forward movement
    sim.request_delta_v(-v)

    # Reset inclination
    sim.set_i(0)