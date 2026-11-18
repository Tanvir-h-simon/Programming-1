s = input("Enter a string:")
t = ""

while len(s) != 0: # len(s) > 0
    c = s[0]
    s = s[1:]

    if c == 's':
        pass
    elif c == 'e':
        t = t + 'E'
    else:
        t = t + '_'

print(t)