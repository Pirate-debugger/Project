# Input the first time (hours and minutes)
hour1 = int(input("Enter hours for the first time: "))
minute1 = int(input("Enter minutes for the first time: "))

# Input the second time (hours and minutes)
hour2 = int(input("Enter hours for the second time: "))
minute2 = int(input("Enter minutes for the second time: "))

# Compare the hours first
if hour1 < hour2 or (hour1 == hour2 and minute1 < minute2):
    print(f"The first time ({hour1}:{minute1}) is earlier.")
else:
    print(f"The second time ({hour2}:{minute2}) is earlier.")