n = int(input("n: "))
if n < 2:
    print("n must be greater than 1")
    exit()

i = 2
while i < n and n % i != 0:
    i = i + 1

is_prime = (i == n)
print(is_prime)