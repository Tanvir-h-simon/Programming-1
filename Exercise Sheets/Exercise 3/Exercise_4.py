# Given function, f(x) = (1 + x)^(1/3)
# f(x) = 1 + (1/3)x - (1*2)/(3*6)*x^2 + (1*2*5)/(3*6*9)*x^3 - (1*2*5*8)/(3*6*9*12)*x^4 + ...
#
# Identify the individual terms (excluding the initial 1):
# t1 = x/3
# t2 = -(1*2)/(3*6) * x^2
# t3 = (1*2*5)/(3*6*9) * x^3
# t4 = -(1*2*5*8)/(3*6*9*12) * x^4
#
# Calculate the ratio between consecutive terms:
# t2/t1 = -2*x/6
# t3/t2 = -5*x/9
# t4/t3 = -8*x/12
#
# Identify the pattern in the ratios:
# Numerators:   2, 5, 8, 11, ...  (common difference = 3)
# Denominators: 6, 9, 12, 15, ... (common difference = 3)
# Sign: Always negative
# x: Power increases by 1 in every next term
#
# Find the general ratio:
# For t(k+1)/t(k):
# Numerator   = 3*k - 1
# Denominator = 3*(k + 1)
# Therefore, t(k+1)/t(k) = -(3*k - 1)*x / (3*(k + 1))
# Derive the recurrence relation: t(k+1) = t(k) * (-(3*k - 1)*x / (3*(k + 1)))
#
# Initial values:
# Initial sum = 1 + x/3
# Current term = t1 = x/3
#
# Note: n counts all summands, including the initial 1.
# Therefore, after initialization, calculate n-2
# additional terms.

def bino(x: float, n: int) -> float:
    # Initialize
    total = 1 + x / 3
    t = x / 3

    for k in range(1, n - 1): # (n - 1): first term is 1, second term is x / 3
        t = -t * ((3 * k - 1) * x / (3 * (k + 1)))
        total += t

    return total

print(bino(0.5, 4))