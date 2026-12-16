n = int(input("n: "))
if n < 2:
    print("n must be greater than 1")
    exit()

is_prime = True
for i in range(2, n):
    if n % i == 0:
        is_prime = False
        break

print(is_prime)