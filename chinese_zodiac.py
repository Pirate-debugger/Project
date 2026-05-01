# Input birth year
year = int(input("Enter your birth year: "))

# Chinese zodiac signs in order
zodiacs = ["Rat", "Ox", "Tiger", "Rabbit", "Dragon", "Snake", 
           "Horse", "Goat", "Monkey", "Rooster", "Dog", "Pig"]

# Calculate zodiac sign based on the year
zodiac_sign = zodiacs[year % 12]

# Output the result
print(f"Your Chinese zodiac sign is: {zodiac_sign}")
