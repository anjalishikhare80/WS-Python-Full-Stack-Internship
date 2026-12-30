
n = int(input("Enter the number of rows: "))


print("\n1. Square Star Pattern")

for i in range(n):
    for j in range(n):
        print("*", end=" ")
    print()


print("\n2. Right Triangle Star Pattern")

for i in range(1, n + 1):
    for j in range(i):
        print("*", end=" ")
    print()


print("\n3. Inverted Triangle Star Pattern")

for i in range(n, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()


print("\n4. Number Triangle Pattern")

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()


print("\n5. Pyramid Star Pattern")

for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end=" ")
    for j in range(2 * i - 1):
        print("*", end=" ")
    print()


print("\n6. Diamond Star Pattern")

for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end=" ")
    for j in range(2 * i - 1):
        print("*", end=" ")
    print()

for i in range(n - 1, 0, -1):
    for j in range(n - i):
        print(" ", end=" ")
    for j in range(2 * i - 1):
        print("*", end=" ")
    print()


print("\n7. Floyd's Triangle")

number = 1

for i in range(1, n + 1):
    for j in range(i):
        print(number, end=" ")
        number = number + 1
    print()


print("\n8. Alphabet Triangle")

for i in range(1, n + 1):
    for j in range(i):
        print(chr(65 + j), end=" ")
    print()


print("\n9. Hollow Square Pattern")

for i in range(n):
    for j in range(n):
        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()


print("\n10. Butterfly Star Pattern")

for i in range(1, n + 1):
    for j in range(i):
        print("*", end=" ")
    for j in range(2 * (n - i)):
        print(" ", end=" ")
    for j in range(i):
        print("*", end=" ")
    print()

for i in range(n - 1, 0, -1):
    for j in range(i):
        print("*", end=" ")
    for j in range(2 * (n - i)):
        print(" ", end=" ")
    for j in range(i):
        print("*", end=" ")
    print()
