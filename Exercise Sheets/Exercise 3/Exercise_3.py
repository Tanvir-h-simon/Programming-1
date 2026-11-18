import random

num = int(input("Enter a number: "))

def guess(n: int) -> None:
    if n == num:
        print("Correct")
    elif n > num:
        print("The number is greater")
    else:
        print("The number is smaller")


guess(random.randint(1, 100))