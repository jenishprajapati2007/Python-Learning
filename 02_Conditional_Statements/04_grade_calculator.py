marks = int(input("Enter your marks (0-100): "))

if marks >= 90 and marks <= 100:
    print("Grade: A+")
elif marks >= 80:
    print("Grade: A")
elif marks >= 70:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
elif marks >= 50:
    print("Grade: D")
elif marks >= 35:
    print("Grade: Pass")
elif marks >= 0:
    print("Grade: Fail")
else:
    print("Invalid Marks!")

