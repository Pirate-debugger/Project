# Take student's marks as input
marks = float(input("Enter the student's marks: "))

# Determine the grade based on the marks
if marks >= 90:
    print("Grade: A")
elif marks >= 80: 
    print("Grade: B")
elif marks >= 70:
    print("Grade: C")
elif marks >= 60:
    print("Grade: D")
else:
    print("Grade: F")
