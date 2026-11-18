def f(x: float) -> float:
    return x**3 - 1.8 * x**2 - 1.2 * x + 1.6

# Iterative
def root(l: float, r: float, eps: float) -> float:
    while r - l >= eps:
        m = (l + r) / 2
        if f(m) == 0:
            return m  # hit the zero exactly
        if f(l) * f(m) < 0:
            r = m  # zero is in the left half
        else:
            l = m  # zero is in the right half
    return (l + r) / 2


# Recursive
def root_rec(l: float, r: float, eps: float) -> float:
    m = (l + r) / 2
    if r - l < eps:
        return m
    if f(m) == 0:
        return m

    if f(l) * f(m) < 0:
        return root_rec(l, m, eps) # Continue with left half
    else:
        return root_rec(m, r, eps) # Continue with right half


print(root(0.0, 1.5, 0.0001))
print(root_rec(0.0, 1.5, 0.0001))