n = int(input("Enter n: "))

total = 0
i = 1

while True:
    total = total + i
    i += 1
    if i > n:
        break

print("Sum:", total)