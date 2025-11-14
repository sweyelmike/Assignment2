word = input("Enter a word: ")

clean_word = word.lower()

if clean_word == clean_word[::-1]:
    print("It is a palindrome.")
else:
    print("It is not a palindrome.")
