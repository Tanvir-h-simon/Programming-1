def flatten(seq):
    result = []

    for element in seq:
        if type(element) == list or type(element) == tuple:
            result.extend(flatten(element))
        else:
            result.append(element)

    return result

print(flatten([(1, 2), "Python", ["a", [1, 7]], 1, 1.3]))