n = int(input("n: "))

a = 0
b = 1
for i in range(1, n):
    sum = a + b
    a = b # Update a
    b = sum # Update b

print(b)