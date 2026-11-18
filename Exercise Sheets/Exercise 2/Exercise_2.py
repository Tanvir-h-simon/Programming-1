def f(x):
    return x * x - 2

l = 1.0
r = 2.0
eps = 0.000001

if not (l < r and f(l) * f(r) < 0.0):
    result = None
else:
    m = (l + r) / 2
    while r - l > eps and f(m) != 0.0:
        if f(l) * f(m) < 0.0:
            r = m  # Zero is in the left half
        else:
            l = m  # Zero is in the right half
        m = (l + r) / 2
    result = m

print(result)