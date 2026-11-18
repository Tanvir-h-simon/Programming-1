a = int(input("a: "))
n = int(input("n: "))

if (a < 0 or n < 0):
     exit()

r = 1

while n != 0:
    if n % 2 == 0:
        a = a * a
        n = n // 2
    else:
        r = r * a
        n = n - 1
print(r)