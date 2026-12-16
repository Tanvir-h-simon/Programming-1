n = int(input("n: "))

scheme = []
for i in range(n):
    row = list(map(int, input("Row " + str(i) + ": ").split()))
    scheme.append(row)

found = False
for i in range(n):
    for j in range(n - 1):
        if scheme[i][j + 1] == scheme[i][j] + 1:
            print("(" + str(i) + ", " + str(j) + ")")
            found = True

if not found:
    print("No such position.")
