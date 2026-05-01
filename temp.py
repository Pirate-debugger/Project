# Ask the user to enter the temperature in Celsius
temperature = float(input("Enter the temperature in Celsius: "))

# Check the temperature range and print the corresponding result
if temperature < 15:
    print("It's cold.")
elif 15 <= temperature <= 30:
    print("It's warm.")
else:
    print("It's hot.")