# Hemanth M. - Python Calculator
# Beginner project: addition, subtraction, multiplication and division.

print("===== HEMANTH'S PYTHON CALCULATOR =====")

while True:
    print("\nChoose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ").strip()

    if choice == "5":
        print("Thank you for using my calculator. Goodbye!")
        break

    if choice not in ("1", "2", "3", "4"):
        print("Invalid choice. Please enter a number from 1 to 5.")
        continue

    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("Please enter valid numbers, such as 10 or 2.5.")
        continue

    if choice == "1":
        print("Result:", num1 + num2)
    elif choice == "2":
        print("Result:", num1 - num2)
    elif choice == "3":
        print("Result:", num1 * num2)
    elif choice == "4":
        if num2 == 0:
            print("Cannot divide by zero. Please try again.")
        else:
            print("Result:", num1 / num2)
