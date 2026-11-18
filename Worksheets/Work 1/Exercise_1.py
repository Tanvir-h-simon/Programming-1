import math

# PI = 4 * (1 - 1/3 + 1/5 - 1/7 + 1/9 - 1/11 + 1/13 - 1/15 + 1/17 - 1/19 + 1/21)
total = 0
n = 0
while n < 11:
    total += pow(-1, n) / ((2 * n) + 1)
    n += 1

PI = 4 * total
error = math.pi - PI

print(PI)
print(error)