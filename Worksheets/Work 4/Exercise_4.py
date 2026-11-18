list = []

with open("park_story.txt", "r") as file:
    # content = file.read()
    # print(content)

    for line in file:
        lines = line.rstrip()
        for word in line.split():
            list.append(word)
    # words = file.read().split()
    # print(words)

print(list)

sorted_list = sorted(list, key=len)
print(sorted_list)


