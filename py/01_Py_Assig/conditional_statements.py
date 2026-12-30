print("\n1. Greatest Among Three Numbers")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Greatest number is:", a)
elif b >= a and b >= c:
    print("Greatest number is:", b)
else:
    print("Greatest number is:", c)


print("\n2. Check Leap Year")

year = int(input("Enter a year: "))

if year % 400 == 0:
    print(year, "is a leap year")
elif year % 100 == 0:
    print(year, "is not a leap year")
elif year % 4 == 0:
    print(year, "is a leap year")
else:
    print(year, "is not a leap year")


print("\n3. Positive, Negative or Zero")

number = float(input("Enter a number: "))

if number > 0:
    print("Number is positive")
elif number < 0:
    print("Number is negative")
else:
    print("Number is zero")


print("\n4. Grading System Using Marks")

marks = float(input("Enter your marks: "))

if marks >= 90 and marks <= 100:
    print("Grade A")
elif marks >= 75 and marks < 90:
    print("Grade B")
elif marks >= 60 and marks < 75:
    print("Grade C")
elif marks >= 40 and marks < 60:
    print("Grade D")
elif marks >= 0 and marks < 40:
    print("Fail")
else:
    print("Invalid marks")


print("\n5. Simple Login Validation")

username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "12345":
    print("Login successful")
else:
    print("Invalid username or password")


print("\n6. Divisible by 5 and 11")

number = int(input("Enter a number: "))

if number % 5 == 0 and number % 11 == 0:
    print(number, "is divisible by both 5 and 11")
else:
    print(number, "is not divisible by both 5 and 11")
