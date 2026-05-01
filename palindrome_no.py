# Ask for the word input
word = input("Enter a word: ")

# Check if the word is equal to its reverse
if word == word[::-1]:
    print("The word is a palindrome.")
else:
    print("The word is not a palindrome.")
