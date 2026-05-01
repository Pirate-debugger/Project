# enter the number
number = int(input("Enter an integer: "))

# Calculate the square root of the number
sqrt = number ** 0.5

# Check if the square root is an integer
if sqrt.is_integer():
    print(f"{number} is a perfect square.")
else:
    print(f"{number} is not a perfect square.")
