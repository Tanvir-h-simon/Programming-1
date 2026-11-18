names = (("John", 23), ("Randy", 19), ("Tina", 23), ("Andrea", 30), ("Eve", 22), ("Henry", 24)) # 2-element tuples

# print(names)
# print(names[0])
# print(names[1])

def search_name(given_name):
    for name, age in names:
        if name == given_name:
            return True
    return False

print(search_name("John"))
print(search_name("Henry"))
print(search_name("Hossain"))