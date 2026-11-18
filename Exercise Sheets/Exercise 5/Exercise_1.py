tu = (1, 2)
li = [1, 2]
di = {"a": 1, "b": 2}

# Print the value 1
print("Read access:")
print(tu[0])
print(li[0])
print(di["a"])

# Replace 1 with 3
print("\nWrite access:")

try:
    tu[0] = 3
except TypeError as e:
    print("Tuple error:", e)

tu_list = list(tu)
tu_list[0] = 3
tu = tuple(tu_list)
print(tu)

li[0] = 3
print(li)

di["a"] = 3
print(di)

# Append the number 4
print("\nAppend 4:")

tu = tu + (4,) # New tuple
li.append(4)
di["c"] = 4 # A dictionary needs a key for the new value

print(tu)
print(li)
print(di)

# Output all values in a loop
print("\nLoop over :")
for x in tu:
    print(x, end=" ")
print()

for x in li:
    print(x, end=" ")
print()

for v in di.values():
    print(v, end=" ")
print()