import itertools
from ufo_autopilot import flight_distance_mult

def fac(m: int=1, n: int=1) -> int:
    if m < n:
        return 1

    # If m == n, prevents multiplying it twice
    if m == n:
        return n

    return n * fac(m - 1, n + 1) * m

def find_shortest_route(destinations: list) -> list:
    routes = list(itertools.permutations(destinations))
    # print("Every possible routes: ", routes)
    # print(routes[0])
    # print(routes[1])
    shortest_route = list(routes[0]) # Initialization
    shortest_distance = flight_distance_mult(shortest_route, 0.0)

    for route in routes:
        route_list = list(route)
        route_distance = flight_distance_mult(route_list, 0.0)

        if route_distance < shortest_distance:
            shortest_distance = route_distance
            shortest_route = route_list # Update the shortest_route

    return shortest_route