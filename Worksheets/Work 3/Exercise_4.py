# def funct():
#     global w
#     w = "local variable"
#     print(w) # Output: local variable
#     w = "no local variable"
#     print(w) # Output: no local variable
#
# w = "global variable"
# funct()
# print(w) # Output: no local variable

def funct():
    print(w) # Output: global variable
    # Because Python determines variable scope statically at compile time, any assignment to w within
    # a function binds w to the local scope for the entire function body, causing an UnboundLocalError
    # when w is referenced before its local assignment.
    # w = "no local variable"
    print(w) # Output: no local variable

w = "global variable"
funct()
print(w) # Output: no local variable

print()


def funct():
    global w
    print(w) # Output: global variable
    w = "no local variable"
    print(w) # Output: no local variable

w = "global variable"
funct()
print(w) # Output: no local variable