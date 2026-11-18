def sum(to, fro):
    result = 0
    for i in range (fro, to + 1):
        result += i
    return result

print(sum(10, 3))