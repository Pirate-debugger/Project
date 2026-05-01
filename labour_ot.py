# Input the hourly rate
rate = float(input("Enter your hourly rate: "))
# Input the hours worked
hours = float(input("Enter the number of hours worked: "))

# Calculate regular pay and overtime pay
if hours > 40:
    regular_pay = 40 * rate
    overtime_pay = (hours - 40) * (rate * 1.5)
    total_pay = regular_pay + overtime_pay
    print(f"Total pay: ${total_pay:.2f}")
else:
    total_pay = hours * rate
    print(f"Total pay: ${total_pay:.2f}")
