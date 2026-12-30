print("\n1. Print Numbers from 1 to 100")

for i in range(1, 101):
    print(i, end=" ")

print()


print("\n2. Print Even Numbers Between 1 and 100")

for i in range(2, 101, 2):
    print(i, end=" ")

print()


print("\n3. Sum of First N Natural Numbers")

n = int(input("Enter a number: "))

total = 0

for i in range(1, n + 1):
    total = total + i

print("Sum of natural numbers:", total)


print("\n4. Multiplication Table")

number = int(input("Enter a number: "))

for i in range(1, 11):
    print(number, "x", i, "=", number * i)


print("\n5. Factorial of a Number")

number = int(input("Enter a number: "))

factorial = 1

if number < 0:
    print("Factorial is not defined for negative numbers")
else:
    for i in range(1, number + 1):
        factorial = factorial * i

    print("Factorial:", factorial)


print("\n6. Reverse a Given Number")

number = int(input("Enter a number: "))

reverse = 0
temp = abs(number)

while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp = temp // 10

if number < 0:
    reverse = -reverse

print("Reverse number:", reverse)


print("\n7. Count Digits in a Number")

number = int(input("Enter a number: "))

temp = abs(number)
count = 0

if temp == 0:
    count = 1
else:
    while temp > 0:
        count = count + 1
        temp = temp // 10

print("Total digits:", count)


print("\n8. Check Prime Number")

number = int(input("Enter a number: "))

if number <= 1:
    print(number, "is not a prime number")
else:
    is_prime = True

    for i in range(2, number):
        if number % i == 0:
            is_prime = False
            break

    if is_prime:
        print(number, "is a prime number")
    else:
        print(number, "is not a prime number")


print("\n9. Check Palindrome Number")

number = int(input("Enter a number: "))

temp = number
reverse = 0

if number < 0:
    print(number, "is not a palindrome")
else:
    while temp > 0:
        digit = temp % 10
        reverse = reverse * 10 + digit
        temp = temp // 10

    if number == reverse:
        print(number, "is a palindrome")
    else:
        print(number, "is not a palindrome")


print("\n10. Sum of Digits of a Number")

number = int(input("Enter a number: "))

temp = abs(number)
total = 0

while temp > 0:
    digit = temp % 10
    total = total + digit
    temp = temp // 10

print("Sum of digits:", total)
