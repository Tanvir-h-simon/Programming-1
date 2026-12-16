from ufosim3_2_9q import UfoSim
from ufo_autopilot import flight_distance
from ufo_autopilot import fly_to

x = float(input("Enter x coordinate: "))
y = float(input("Enter y coordinate: "))
z = float(input("Enter flight altitude: "))

# The simulation is created and started.
sim = UfoSim()
speedup = 5
scaling = 5
destinations = [(x, y)]
sim.start(speedup, scaling, destinations)

print(f"Calculated distance: {flight_distance(0.0, 0.0, x, y, z):.2f} m")

# Fly the ufo to the destination.
fly_to(sim, x, y, z)

print(f"Actual distance: {sim.get_dist():.2f} m")

# print(f"Error: {sim.get_dist() - flight_distance(0.0, 0.0, x, y, z)} m")

# Terminate the simulation.
sim.terminate()