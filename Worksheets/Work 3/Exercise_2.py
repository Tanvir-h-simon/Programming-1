def is_palindrome(word: str) -> bool:
    # if (word == word[::-1]):
    #     return True
    # else:
    #     return False

    for i in range(0, len(word) // 2):
        if word[i] == word[len(word) - 1 - i]:
            return True
        else:
            return False


print(is_palindrome("anna"))
print(is_palindrome("hello"))
print(is_palindrome("banana"))
print(is_palindrome("bob"))