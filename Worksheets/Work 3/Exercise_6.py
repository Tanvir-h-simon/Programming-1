def is_prefix(s, t):
    # if t.startswith(s):
    #     return True
    # else:
    #     return False
    if s == t[0:len(s)]:
        return True
    else:
        return False

print(is_prefix("East", "Easter"))
print(is_prefix("Easter", "Eastwest"))
print(is_prefix("Easter", "East"))
print(is_prefix("", "East"))