def simple_calculator():
    print("\n--- Simple Calculator ---")

    while True:
        try:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
        except ValueError:
            print("Invalid input. Please enter numbers only.")
          

        operation = input("Enter operation (+, -, *, /) or 'exit' to quit: ")

        if operation.lower() == 'exit':
            print("Exiting calculator.")
            break

        if operation == '+':
            result = num1 + num2
            print(f"Result: {num1} + {num2} = {result}")
        elif operation == '-':
            result = num1 - num2
            print(f"Result: {num1} - {num2} = {result}")
        elif operation == '*':
            result = num1 * num2
            print(f"Result: {num1} * {num2} = {result}")
        elif operation == '/':
            if num2 == 0:
                print("Error: Cannot divide by zero!")
            else:
                result = num1 / num2
                print(f"Result: {num1} / {num2} = {result}")
        else:
            print("Invalid operation. Please choose from +, -, *, /.")
        print("-------------------------\n")





simple_calculator()