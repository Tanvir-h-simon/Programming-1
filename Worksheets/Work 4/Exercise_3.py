def sort(z: list) -> None:
    for i in range(len(z)):
        j = i + 1
        for j in range(len(z)):
            if z[i] < z[j]:
                temp = z[i]
                z[i] = z[j]
                z[j] = temp

list = [3, 2, 4, 5, 1]
sort(list)
print(list)
