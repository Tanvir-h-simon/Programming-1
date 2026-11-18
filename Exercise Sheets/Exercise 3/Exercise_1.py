# def piq1(n):
#     total = 0.0
#     for i in range(1, n + 1):
#         total += 1 / i**2
#
#     return total

def piq1(n: int) -> float:
    total = 0.0
    for i in range(1, n + 1):
        total += 1 / i**2
    return total

print(piq1(1))
print(piq1(2))
print(piq1(100000))
print()

def piq2(eps: float) -> float:
    total = 0.0
    k = 1
    term = 1 / k**2
    while term >= eps:
        total += term
        k += 1
        term = 1 / k**2 # Update term
    return total

print(piq2(1))
print(piq2(0.1))
print(piq2(1e-12))
print()

def piq3(n: int) -> float:
    if n == 1: # Base case: s1 = 1
        return 1.00
    return piq3(n - 1) + (1 / n**2) # s_k = s_k-1 + a_k

print(piq3(1))
print(piq3(2))
print(piq3(500))
