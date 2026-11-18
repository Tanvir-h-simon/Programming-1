n = int(input("n: "))

count = n
while count >= 1:
    line = ""

    for i in range(count):
        line = line + "*"
    print(line)
    count = count // 2