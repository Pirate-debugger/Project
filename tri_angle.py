# Input the first angle
angle1 = float(input("Enter the first angle of the triangle: "))

# Input the second angle
angle2 = float(input("Enter the second angle of the triangle: "))

# Calculate the third angle
angle3 = 180 - (angle1 + angle2)

# Output the third angle
print(f"The third angle of the triangle is: {angle3} degrees")
