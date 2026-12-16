from ufosim3_2_9q import UfoSim
from ufo_autopilot import flight_distance_mult
from ufo_autopilot import fly_to
from ufo_routing import fac
from ufo_routing import find_shortest_route
# from operator import itemgetter

z = float(input("Enter flight altitude: "))

# destinations = [(55.0, 20.0), (-115.0, 95.0), (-116.5, 95.0), (-10.0, -40.0)]
destinations = [(45.0, 10.0), (-20.0, 45.0), (-25.0, -40.0), (20.0, -45.0)]
print(f"Number of possible routes: {fac(len(destinations))}")
destinations = find_shortest_route(destinations)
# destinations.sort(key=itemgetter(0)) # key = x-coordinate

sim = UfoSim()
speedup = 5
scaling = 5
sim.start(speedup, scaling, destinations)

print(f"Calculated distance: {flight_distance_mult(destinations, z):.2f} m")

for p in destinations:
    fly_to(sim, p, z)
fly_to(sim, (0.0, 0.0), z)

print(f"Actual distance: {sim.get_dist():.2f} m")

sim.terminate()

from ufo_autopilot import angle_q1
print("Angel: ", angle_q1((0,0 ), (10, -10)))