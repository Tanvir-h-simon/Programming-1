import math
import time

def distance(p1: tuple, p2: tuple) -> float:
    return math.dist(p1, p2)

def angle_q1(p1: tuple,  p2: tuple) -> float:
    c = distance(p1, p2)  # Hypotenuse
    a = abs(p2[0] - p1[0])
    b = abs(p2[1] - p1[1])

    if c == 0:
        return 0.0

    if b <= a:
        t = b / c
    else:
        t = a / c

    term = t
    total = term
    k = 0

    while term <= -0.000001 or term >= 0.000001:
        term = term * t * t * (2 * k + 1) * (2 * k + 1) / ((2 * k + 2) * (2 * k + 3))
        total = total + term
        k = k + 1

    if b <= a:
        angle_rad = total
    else:
        angle_rad = math.pi / 2 - total

    return angle_rad * 180 / math.pi


def angle(p1: tuple, p2: tuple) -> float:
    x1, y1 = p1
    x2, y2 = p2

    angle = angle_q1(p1, p2)

    if x2 >= x1:
        if y2 >= y1:  # 1st quadrant
            phi = angle
        else:  # 4th quadrant
            phi = 360 - angle
    else:
        if y2 >= y1:  # 2nd quadrant
            phi = 180 - angle
        else:  # 3rd quadrant
            phi = 180 + angle

    # Angle in the range 0 <= phi < 360
    if phi == 360:
        phi = 0.0 # 360 is the same direction as 0

    return phi

def flight_distance(p1: tuple, p2: tuple, z: float) -> float:
    return z + distance(p1, p2) + z

def flight_distance_mult(destinations: list, z: float) -> float:
    if len(destinations) == 0:
        return 0.0

    starting_point = (0.0, 0.0)
    route = [starting_point] + destinations + [starting_point] # Back to starting point
    total = 0.0
    for i in range(0, len(route) - 1):
        total += flight_distance(route[i], route[i + 1], z)
    return total

def format_flight_data(sim) -> str:
    return f"{sim.get_ftime():4.1f} s: {sim.get_x():5.1f} {sim.get_y():5.1f} {sim.get_z():4.1f} "

def fly_to(sim, p: tuple, z: float) -> None:
    takeoff(sim, z)
    cruise(sim, p)
    landing(sim)

def takeoff(sim, z: float) -> None:
    # The ufo flies vertically upwards at 10 km/h.
    print(format_flight_data(sim) + "takeoff with 10 km/h to alt " + str(z) + " m...")
    sim.set_i(90)
    sim.request_delta_v(10)

    # Before reaching the target altitude, the ufo brakes to 1 km/h.
    while sim.get_z() < z - 2:
        time.sleep(0.05)
    print(format_flight_data(sim) + "...slow down to 1 km/h... ")
    sim.request_delta_v(-9)
    
    # When the ufo is close, it stops and aligns itself horizontally.
    while sim.get_z() < z - 0.05:
        time.sleep(0.05)
    print(format_flight_data(sim) + "...stop and turn horizontal")
    sim.request_delta_v(-1)
    sim.set_i(0)

def cruise(sim, p: tuple) -> None:
    # The ufo started in the current position.
    fro_x = sim.get_x()
    fro_y = sim.get_y()

    # Continue toward the destination. The distance to be flown is dist.
    # sim.set_d(int(angle(fro_x, fro_y, x, y)))
    sim.set_d(round(angle((fro_x, fro_y), (p))))
    dist = sim.get_dist() + distance((fro_x, fro_y), (p))
    
    # The ufo accelerates to 15 km/h.
    print(format_flight_data(sim) + "go " + str(sim.get_d()) + " deg with 15 km/h...")
    sim.request_delta_v(15)
    
    # When the distance to the destination is 4 m, the ufo brakes to 1 km/h.
    while dist - sim.get_dist() > 4:
        time.sleep(0.05)
    print(format_flight_data(sim) + "...slow down to 1 km/h... ")
    sim.request_delta_v(-14)

    # When the distance to the destination is 0.05 m, the ufo stops.
    while dist - sim.get_dist() > 0.05:
        time.sleep(0.05)
    print(format_flight_data(sim) + "...stop")
    sim.request_delta_v(-1)

def landing(sim) -> None:
    # The ufo flies vertically downwards at 10 km/h.
    print(format_flight_data(sim) + "landing with 10 km/h")
    sim.set_i(-90)
    sim.request_delta_v(10)
    
    # When the altitude reaches 3 m, the ufo brakes to 1 km/h.
    while sim.get_z() > 3:
        time.sleep(0.05)
    print(format_flight_data(sim) + "...slow down to 1 km/h...")
    sim.request_delta_v(-9)
    
    # The ufo has landed when the altitude is less than or equal to 0.
    while sim.get_z() > 0:
        time.sleep(0.05)
    print(format_flight_data(sim) + "...happily landed")