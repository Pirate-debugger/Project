# Ask the user for the year
year = int(input("Enter a year: "))

# Check if the year is divisible by 100 but not by 400
if year % 100 == 0 and year % 400 != 0:
    print(f"{year} is a century year.")
else:
    print(f"{year} is not a century year.")
