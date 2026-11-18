# import math
# result = math.gcd(a, b)

# def calc_gcd(a, b):
#     while (b != 0) :
#         temp = b
#         b = a % b
#         a = temp
#
#     return a

# def calc_gcd(a, b):
#     if b == 0:
#         return a
#     return calc_gcd(b, a % b)

def calc_gcd(a, b):
    if a == b:
        return a

    if a > b:
        return calc_gcd(a - b, b)
    else:
        return calc_gcd(a, b - a)

print(calc_gcd(10, 2))
print(calc_gcd(2, 10))
print(calc_gcd(48, 18))