word = input("Enter a word with three characters: ")

first = word[0]
last = word[2]

print(word)
print(last + word + first)
print(first + last + word + first + last)
print(last + first + last + word + first + last + first)
print(first + last + first + last + word + first + last + first + last)