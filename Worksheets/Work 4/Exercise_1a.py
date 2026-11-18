names = ("John", "Randy", "Tina", "Andrea", "Eve", "Henry")

def search_name(given_name):
    for name in names:
        if name == given_name:
            return True
    return False

print(search_name("John"))
print(search_name("Henry"))
print(search_name("Hossain"))