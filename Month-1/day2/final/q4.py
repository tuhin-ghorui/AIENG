#Palindrome
def palindrome(word):
    lower_case_word = word.lower()
    reversed_word = ""
    for char in lower_case_word:
        reversed_word = char + reversed_word

    if lower_case_word == reversed_word:
        return True
    else:
        return False

print(palindrome("MaDAm"))
print(palindrome("Python"))
print(palindrome("Dad"))