# Take a number as input from the user
num = int(input("Enter a number: "))

# Check if the number is divisible by both 5 and 7
if num % 5 == 0 and num % 7 == 0:
    print(f"{num} is divisible by both 5 and 7.")
else:
    print(f"{num} is not divisible by both 5 and 7.")
