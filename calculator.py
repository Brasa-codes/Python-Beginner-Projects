# Calculator
def calculate(num1: float, num2: float, operation: str):
    match operation:
        case "+":
            return num1 + num2
        case "-":
            return num1 - num2
        case "*":
            return num1 * num2
        case "/":
            if num2 == 0:
                return "Error: Cannot divide by zero!"
            return num1 / num2
        case "^":
            return num1 ** num2
        case _:
            return "Error: Invalid operation"


def main():
    print("=== Brasa's Calculator ===")
    while True:
        try:
            num1 = float(input("\nEnter the first number: "))
            operation = input("Choose an Operation (+, -, *, /, or ^): ").strip()
            num2 = float(input("Enter the second number: "))
        except ValueError:
            print("Error: Please enter valid numbers.")
            continue

        result = calculate(num1, num2, operation)
        print("Result:", result)

        again = input("\nDo you want to calculate again? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye!")
            break


main()
