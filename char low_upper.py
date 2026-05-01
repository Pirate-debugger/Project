# Input the character
char = input("Enter a character: ")
# Check if the character is uppercase or lowercase
if char.isupper():
    print(f"The character '{char}' is uppercase.")
elif char.islower():
    print(f"The character '{char}' is lowercase.")
else:
    print("The character is not uppercase nor lowercase.")
