from matplotlib import pyplot as plt

# Positions of the planets
x1 = 1.0
y1 = -2.0
x2 = 3.0
y2 = -8.0
x3 = 3.5
y3 = 5.0

# Coefficients s3, s2, s1 of the polynomial
s = [3.40952381, -13.97142857, 8.56190476]

x_max = 4
reso = 100

x_plot = []
y_plot = []
for x in range(x_max * reso):
    x_plot.append(x / reso)
    y_plot.append(s[0] * (x / reso)**3 + s[1] * (x / reso)**2 + s[2] * (x / reso))

plt.figure(figsize=(10, 6))
plt.title("Spaceship Cobra")
plt.xlabel("x")
plt.ylabel("y")
plt.plot(x_plot, y_plot)
plt.plot([x1, x2, x3], [y1, y2, y3], "*g")
plt.plot([0], [0], "ob")
plt.hlines([y1, y2, y3], 0, x_max, "lightgray", ":")
plt.vlines([x1, x2, x3], min(y_plot), max(y_plot), "lightgray", ":")

plt.show()