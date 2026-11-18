a, b, c = map(float, input("Enter a, b and c: ").split())

if a >= b and a >= c:
    largest = a
elif b >= c:
    largest = b
else:
    largest = c

print(largest)