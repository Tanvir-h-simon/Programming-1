lst = ['_', 'A', '_', 'A', 'B', 'A', '_']

print(list(map(lambda s: 0 if s == '_' else 1, lst)))
