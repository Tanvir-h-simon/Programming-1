z = list(map(float, input("Enter the numbers: ").split()))
n = len(z)

# Bubble sort
for i in range(n - 1):
    for j in range(n - 1 - i):
        if z[j] > z[j + 1]:
            temp = z[j]
            z[j] = z[j + 1]
            z[j + 1] = temp

print(z)