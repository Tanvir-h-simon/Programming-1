a = [(a, b, c)
           for a in range(1, 101)
           for b in range(a, 101)
           for c in range(b, 142)  # max c = sqrt(100² + 100²) ≈ 141.4
           if a**2 + b**2 == c**2]

print(a)

c = []
for x in range(1, 101):
    for y in range(x, 101):
        for z in range(y, 142):
            if x**2 + y**2 == z**2:
                c.append((x, y, z))

print(c)
