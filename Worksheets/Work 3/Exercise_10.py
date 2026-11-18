def is_palindrome_rec(word):
    if len(word) <= 1:
        return True

    if word[0] != word[len(word) - 1]:
        return False

    return is_palindrome_rec(word[1 : len(word) - 1]) # stop -> excluding

print(is_palindrome_rec("annna"))