def animal(s): # s = Maya
    bee = "tom"
    print(bee, "and", s, "are animals")
    insect(bee) # bee = tom
def insect(s): # s = tom
    print(bee, "and", s, "are also insects") # bee (global variable) = Maya

bee = "Maya" # Global variable
animal(bee)
print(bee, "is a bee")