def reverse_list(my_list: list) -> list:
    rev_list = []
    while len(my_list) > 0:
        value = my_list.pop()
        rev_list.append(value)
    return rev_list

my_list = ["a","b","c","d"]
my_list = reverse_list(my_list)
print(my_list)