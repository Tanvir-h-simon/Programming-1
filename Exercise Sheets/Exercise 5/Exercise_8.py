import math
import time
import matplotlib.pyplot as plt

def takeoff_circular(sim, x: float, y: float, z: float):
    """
    sim: UFO simulator object
    x: Destination's x-coordinate
    y: Destination's y-coordinate
    z: Desired altitude
    returns: two lists (dist, height) for plotting
    """
    # Start position for the distance calculation
    x_start = sim.get_x()
    y_start = sim.get_y()

    # Lists for the plot, starting at (0, 0)
    dist_list = [0.0]
    z_list = [sim.get_z()]

    dx = x - x_start
    dy = y - y_start

    angle_rad = math.atan2(dy, dx)
    angle_deg = math.degrees(angle_rad) % 360

    sim.set_d(angle_deg)

    v = 2
    sim.request_delta_v(v)

    for di in range(89, -1, -1):
        sim.set_i(di)

        time.sleep(0.01 * (z / 10) * (2 / v))

        dist = math.hypot(sim.get_x() - x_start, sim.get_y() - y_start)
        dist_list.append(dist)
        z_list.append(sim.get_z())

    sim.request_delta_v(-v)
    sim.set_i(0)

    return dist_list, z_list


def plot_takeoff(dist_list, z_list):
    plt.figure(figsize=(10, 6))
    plt.title("Circular Takeoff")
    plt.xlabel("dist")
    plt.ylabel("z")
    plt.plot(dist_list, z_list)
    plt.axis("equal")
    plt.show()