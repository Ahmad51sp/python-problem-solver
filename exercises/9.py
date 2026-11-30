num = int(input("Enter a number: "))

if 1 <= num <= 50:
    print("GRADE: AVERAGE")
elif 51 <= num <= 70:
    print("GRADE: GOOD")
elif 71 <= num <= 100:
    print("GRADE: EXCELLENT")
else:
    print("Invalid number! Please enter between 1 and 100.")
