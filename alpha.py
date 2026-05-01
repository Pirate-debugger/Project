char = input("Enter a character: ")

if char.lower() in 'aeiou':
    print(f"{char} is a vowel.")
elif char.isalpha():
    print(f"{char} is a consonant.")
else:
    print("Please enter a valid alphabetic character.")