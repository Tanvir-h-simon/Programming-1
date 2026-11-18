n = 5
k = 0
i = 0
while i < n:
    j = i
    while j < n:
        k = k + 1
        print(k, i, j)
        j = j + 1
    i = i + 1
    print()