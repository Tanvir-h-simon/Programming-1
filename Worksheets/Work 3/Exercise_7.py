def is_substring(s, t):
    # if s in t:
    #     return True
    # else:
    #     return False

    # if t.find(s) == -1: # Index Not found
    #     return False
    # else:
    #     return True

    for i in range(0, len(t)):
        if t[i : i + len(s)] == s:
            return True

    return False

print(is_substring("twest", "Eastwest"))
print(is_substring("ll", "hello"))
print(is_substring("hello", "hi"))