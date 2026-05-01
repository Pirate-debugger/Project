# Ask for password input
password = input("Enter a password: ")

# Check the conditions
if len(password) >= 8 and any(c.isalpha() for c in password) and any(c.isdigit() for c in password):
    print("Password is secure.")
else:
    print("Password is not secure.")
