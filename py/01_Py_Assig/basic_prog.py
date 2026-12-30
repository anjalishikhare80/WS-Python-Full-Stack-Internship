
print("1. Swap Two Numbers")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Before swapping:", a, b)

temp = a
a = b
b = temp

print("After swapping:", a, b)


print("\n2. Area of a Rectangle")

length = float(input("Enter length: "))
breadth = float(input("Enter breadth: "))

area = length * breadth

print("Area of rectangle:", area)


print("\n3. Calculate Simple Interest")

principal = float(input("Enter principal amount: "))
rate = float(input("Enter rate of interest: "))
time = float(input("Enter time in years: "))

simple_interest = (principal * rate * time) / 100

print("Simple Interest:", simple_interest)


print("\n4. Celsius to Fahrenheit")

celsius = float(input("Enter temperature in Celsius: "))

fahrenheit = (celsius * 9 / 5) + 32

print("Temperature in Fahrenheit:", fahrenheit)


print("\n5. Average of Five Subjects")

subject1 = float(input("Enter marks of subject 1: "))
subject2 = float(input("Enter marks of subject 2: "))
subject3 = float(input("Enter marks of subject 3: "))
subject4 = float(input("Enter marks of subject 4: "))
subject5 = float(input("Enter marks of subject 5: "))

total = subject1 + subject2 + subject3 + subject4 + subject5
average = total / 5

print("Total Marks:", total)
print("Average Marks:", average)


print("\n6. Check Even or Odd")

number = int(input("Enter a number: "))

if number % 2 == 0:
    print(number, "is an Even number")
else:
    print(number, "is an Odd number")
