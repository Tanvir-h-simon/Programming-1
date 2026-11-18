# from math import factorial
#
# n = int(input("n: "))
# print(factorial(n))

n = int(input("n: "))

fact = 1
for i in range(1, n + 1):
    fact = i * fact

print(fact)