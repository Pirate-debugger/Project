def check_even_odd():
    num = int(input("Enter a number: "))
    if num % 2 == 0:
        print(f"{num} is even.")
    else:
        print(f"{num} is odd.")

def check_positive_negative_zero():
    num = float(input("Enter a number: "))
    if num > 0:
        print(f"{num} is positive.")
    elif num < 0:
        print(f"{num} is negative.")
    else:
        print(f"{num} is zero.")

def find_max_of_three():
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    num3 = float(input("Enter third number: "))
    max_num = max(num1, num2, num3)
    print(f"The maximum number is: {max_num}")

def main():
    while True:
        print("\nMenu:")
        print("1. Check if a number is even or odd.")
        print("2. Check if a number is positive, negative, or zero.")
        print("3. Find the maximum of three numbers.")
        print("4. Exit.")
        
        choice = input("Enter your choice (1/2/3/4): ")
        
        if choice == '1':
            check_even_odd()
        elif choice == '2':
            check_positive_negative_zero()
        elif choice == '3':
            find_max_of_three()
        elif choice == '4':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()
