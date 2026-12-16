import math

x1 = float(input("Enter x1 of the first point: "))
y1 = float(input("Enter y1 of the first point: "))
x2 = float(input("Enter x2 of the second point: "))
y2 = float(input("Enter y2 of the second point: "))

# Three co-ordinates are: (x1, y1), (x2, y2) and (x2, y1), a right triangle
c = math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1))  # Hypotenuse
a = x2 - x1
b = y2 - y1

if b == 0:
    angle_deg = 0.0
else:
    t = a / c
    term = t
    total = term
    k = 0

    while term <= -0.000001 or term >= 0.000001:
        term = term * t * t * (2 * k + 1) * (2 * k + 1) / ((2 * k + 2) * (2 * k + 3))
        total = total + term
        k = k + 1

    angle_rad = math.pi / 2 - total
    angle_deg = angle_rad * 180 / math.pi

print("The angle is:", angle_deg)