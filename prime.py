# Ask the user to enter a number
num = int(input("Enter a number: "))
# Check if the number is less than 2
if num <= 1:
    print(f"{num} is not a prime number.")
else:
    # Assume the number is prime
    it_is_prime = True
    # Check if the number can be divided by any number between 2 and num-1
    for i in range(2, num):
        if num % i == 0:
            it_is_prime = False
            break

    # Print the result
    if it_is_prime:
        print(f"{num} is a prime number.")
    else:
        print(f"{num} is not a prime number.")
