def rev(s:str) -> str:
    # return s[::-1] # [start, end, step]

    # reversed_s = ""
    # for char in range(len(s) -1, -1, -1): #  range(start, end, step)
    #     reversed_s += s[char]
    # return reversed_s

    reversed_s = ""
    for char in s:
        reversed_s = char + reversed_s # New character + reversed_s
    return reversed_s

print(rev("esel"))
print(rev(""))