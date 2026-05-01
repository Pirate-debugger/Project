"""# Ask the user for their age and if they have passed the driving test
age = int(input("Enter your age: "))
passed_test = input("Have you passed the driving test? (yes/no): ").lower()

# Check if the person is eligible for a driving license
if age >= 18 and passed_test == 'yes':
    print("You are eligible for a driving license.")
else:
    print("You are not eligible for a driving license.")"""