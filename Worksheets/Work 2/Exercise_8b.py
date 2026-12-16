n = int(input("n: "))

for row in range(n):
    line = ""
    for col in range(n):
        if col < row:
            line = line + "0 "
        else:
            line = line + "1 "
    print(line)
