# Predefined username and password
correct_username = "jarvis"
correct_password = "123456"

# Ask the user for their username and password
username = input("Enter your username: ")
password = input("Enter your password: ")

# Check if the entered credentials are correct
if username == correct_username and password == correct_password:
    print("Access Granted")
else:
    print("Access Denied")
