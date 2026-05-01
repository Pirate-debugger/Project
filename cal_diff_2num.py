# Ask the user to enter two numbers
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Calculate the absolute difference
difference = abs(num1 - num2)

# Print whether the difference is large or small
if difference > 50:
    print("The difference is large.")
else:
    print("The difference is small.")