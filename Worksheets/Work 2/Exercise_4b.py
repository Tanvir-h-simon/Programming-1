a, b = map(int, input("Enter a and b: ").split())

if a <= 0 or b <= 0:
    print(-1)
else:
    while a != b:
        if a > b:
            a = a - b
        else:
            b = b - a
    print(a)
