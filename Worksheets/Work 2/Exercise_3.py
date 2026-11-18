s = input("Enter a string: ")

string = ""
i = 0
while i <= len(s):
    if i > 1 and i % 3 == 0:
        string = string + s[i - 1] # O-based index
    i += 1

print(string)
