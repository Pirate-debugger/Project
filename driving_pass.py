age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible for a driving test.")
    passed_test = input("Have you passed the driving test? (yes/no): ")

    if passed_test == "yes":
        print("You are eligible for a driving license.")
    else:
        print("You are not eligible for a driving license.")
else:
    print("You are not eligible for a driving test.")
