def calc_sequence(k):
    if k == 1:
        return 1

    return (k - 1) + calc_sequence(k - 1)

print(calc_sequence(5))
print(calc_sequence(6))
print(calc_sequence(7))