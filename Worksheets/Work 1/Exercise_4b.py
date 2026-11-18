import math

x1 = float(input("x1:"))
y1 = float(input("y1:"))
x2 = float(input("x2:"))
y2 = float(input("y2:"))
z = float(input("z:"))

# Drone flies straight up from (x1, y1, 0.0) to (x1, y1, z) = z
# Drone flies straight up from (x1, y1, z) to (x2, y2, z) = math.sqrt((x2-x1)**2 + (y2-y1)**2)
# Drone flies straight up from (x2, y2, z) to (x2, y2, 0.0) = z
cartesian_dis = math.sqrt((x2-x1)**2 + (y2-y1)**2)
distance = z + cartesian_dis + z

print(distance)