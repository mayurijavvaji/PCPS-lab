while True:
    print("\n--- Calculator ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Modulus")
    print("6. Exit")

    choice = int(input("Enter choice (1-6): "))

    if choice == 6:
        print("Exiting...")
        break
    elif choice == 1 or choice == 2 or choice == 3 or choice == 4 or choice == 5:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if choice == 1:
            print("Result:", a + b)
        elif choice == 2:
            print("Result:", a - b)
        elif choice == 3:
            print("Result:", a * b)
        elif choice == 4:
            if b == 0:
                print("Error! Cannot divide by zero.")
            else:
                print("Result:", a / b)
        elif choice == 5:
            if b == 0:
                print("Error! Cannot find modulus by zero.")
            else:
                print("Result:", a % b)
    else:
        print("Invalid choice!")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
choice = int(input("Enter your choice: "))
if choice == 1:
    print("Addition =", a + b)
elif choice == 2:
    print("Subtraction =", a - b)
elif choice == 3:
    print("Multiplication =", a * b)
elif choice == 4:
    print("Division =", a / b)
else:
    print("Invalid choice")