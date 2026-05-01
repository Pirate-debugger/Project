# Predefined username and password
correct_username = "jarvis"
correct_password = "suraj123"

# Maximum number of attempts
max_attempts = 3

# Initialize attempt counter
attempts = 0

# Loop for login attempts
while attempts < max_attempts:
    # Ask for username and password
    username = input("Enter your username: ")
    password = input("Enter your password: ")

    # Check if credentials are correct
    if username == correct_username and password == correct_password:
        print("Login successful!")
        break  # Exit the loop if login is successful
    else:
        attempts += 1
        print(f"Incorrect credentials. You have {max_attempts - attempts} attempt(s) left.")

# If the user has used up all attempts, lock them out
if attempts == max_attempts:
    print("You have been locked out due to too many failed login attempts.")
