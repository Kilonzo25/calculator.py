def main():
    print("=== Simple Calculator ===")
    
    # Get the first number
    try:
        num1 = float(input("Enter the first number: "))
    except ValueError:
        print("Invalid input! Please enter a valid number.")
        return
    
    # Get the second number
    try:
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("Invalid input! Please enter a valid number.")
        return
    
    # Get the operation
    print("\nAvailable operations:")
    print("+ for addition")
    print("- for subtraction")
    print("* for multiplication")
    print("/ for division")
    
    operation = input("\nEnter the operation (+, -, *, /): ").strip()
    
    # Perform the calculation
    if operation == '+':
        result = num1 + num2
        print(f"\n{num1} + {num2} = {result}")
    elif operation == '-':
        result = num1 - num2
        print(f"\n{num1} - {num2} = {result}")
    elif operation == '*':
        result = num1 * num2
        print(f"\n{num1} * {num2} = {result}")
    elif operation == '/':
        if num2 == 0:
            print("\nError: Cannot divide by zero!")
        else:
            result = num1 / num2
            print(f"\n{num1} / {num2} = {result}")
    else:
        print("\nInvalid operation! Please use +, -, *, or /")

if __name__ == "__main__":
    main()