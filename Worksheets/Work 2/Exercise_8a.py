n = int(input("n: "))

number = n * n
for row in range(n):
    line = ""
    for col in range(n):
        line = line + str(number) + " "
        number = number - 1
    print(line)