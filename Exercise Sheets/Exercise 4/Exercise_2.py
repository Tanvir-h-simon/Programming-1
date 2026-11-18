def loc_min(z: list) -> int:
    is_found = False
    for i in range(1, len(z) - 1):
        if z[i] < z[i - 1] and z[i] < z[i + 1]:
            return i
    return -1

print(loc_min([]))
print(loc_min([1.0]))
print(loc_min([1.1, 1.0]))
print(loc_min([1.1, 1.2, 1.3]))
print(loc_min([1.1, 1.0, 1.1, 1.2, 1.1, 1.0, 0.9]))
w = [3.41*(x/1000)**3-13.97*(x/1000)**2+9.56*x/1000 for x in range(0, 4000)]
print(loc_min(w)/1000)