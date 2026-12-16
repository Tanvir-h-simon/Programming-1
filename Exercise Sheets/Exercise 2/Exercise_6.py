n = int(input("n: "))

# First line
full = ""
for i in range(n):
    full = full + "*"
print(full)

# Upper half
count = n // 4
while count >= 1:
    line = ""
    for i in range(count):
        line = line + "*"
    for i in range(n - 2 * count):
        line = line + " "
    for i in range(count):
        line = line + "*"
    print(line)
    count = count // 2

# Lower half
count = 1
while count <= n // 4:
    line = ""
    for i in range(count):
        line = line + "*"
    for i in range(n - 2 * count):
        line = line + " "
    for i in range(count):
        line = line + "*"
    print(line)
    count = count * 2

# Last line
print(full)