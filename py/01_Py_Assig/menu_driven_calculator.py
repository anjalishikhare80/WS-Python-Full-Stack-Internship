
history = []

while True:
    print("\n===== CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    print("6. Modulus")
    print("7. Power")
    print("8. Floor Division")
    print("9. Calculation History")

    choice = int(input("Enter your choice: "))

    if choice == 5:
        print("Thank you!")
        break

    elif choice == 9:
        if len(history) == 0:
            print("No calculation history")
        else:
            print("\nCalculation History:")
            for item in history:
                print(item)

    elif choice >= 1 and choice <= 8:

        if choice == 1 or choice == 2 or choice == 3 or choice == 4 or choice == 6 or choice == 7 or choice == 8:

            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == 1:
                result = a + b
                print("Result:", result)
                history.append(str(a) + " + " + str(b) + " = " + str(result))

            elif choice == 2:
                result = a - b
                print("Result:", result)
                history.append(str(a) + " - " + str(b) + " = " + str(result))

            elif choice == 3:
                result = a * b
                print("Result:", result)
                history.append(str(a) + " * " + str(b) + " = " + str(result))

            elif choice == 4:
                if b != 0:
                    result = a / b
                    print("Result:", result)
                    history.append(str(a) + " / " + str(b) + " = " + str(result))
                else:
                    print("Cannot divide by zero")

            elif choice == 6:
                if b != 0:
                    result = a % b
                    print("Result:", result)
                    history.append(str(a) + " % " + str(b) + " = " + str(result))
                else:
                    print("Cannot calculate modulus by zero")

            elif choice == 7:
                result = a ** b
                print("Result:", result)
                history.append(str(a) + " ** " + str(b) + " = " + str(result))

            elif choice == 8:
                if b != 0:
                    result = a // b
                    print("Result:", result)
                    history.append(str(a) + " // " + str(b) + " = " + str(result))
                else:
                    print("Cannot perform floor division by zero")

    else:
        print("Invalid choice")
