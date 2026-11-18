x = float(input("x: "))
n = int(input("n: "))

summation = 1.0
term = 1.0
for i in range(1, n + 1):
    term = term * x / i
    summation += term

print(summation)