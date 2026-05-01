# Ask the user for an integer input
number = int(input("Enter an integer: "))

# Check if the number is a multiple of 3 or 5
if number % 3 == 0 and number % 5 == 0:
    print("The number is a multiple of both 3 and 5.")
elif number % 3 == 0:
    print("The number is a multiple of 3.")
elif number % 5 == 0:
    print("The number is a multiple of 5.")
else:
    print("The number is not a multiple of 3 or 5.")
