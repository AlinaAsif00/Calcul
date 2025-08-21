# Function to perform calculation
def calculate(num1, num2, operator):
    if operator == '+':
        return num1 + num2
    elif operator == '-':
        return num1 - num2
    elif operator == '*':
        return num1 * num2
    elif operator == '/':
        if num2 == 0:
            return "Error! Division by zero."
        return num1 / num2
    else:
        return "Invalid operator!"

# Function to save history
def save_history(expression, result):
    with open("history.txt", "a") as file:
        file.write(f"{expression} = {result}\n")

# Function to view history
def view_history():
    try:
        with open("history.txt", "r") as file:
            print("\n--- Calculation History ---")
            print(file.read())
    except FileNotFoundError:
        print("No history found yet!")

# Main program
def main():
    memory = 0  # store last result

    while True:
        print("\nOptions: ")
        print("1. New Calculation")
        print("2. Use Memory (last result)")
        print("3. View History")
        print("4. Exit")

        choice = input("Choose option (1-4): ")

        if choice == '1':
            num1 = float(input("Enter first number: "))
            operator = input("Enter operator (+, -, *, /): ")
            num2 = float(input("Enter second number: "))

            result = calculate(num1, num2, operator)
            print("Result:", result)

            memory = result  # store last result
            save_history(f"{num1} {operator} {num2}", result)

        elif choice == '2':
            print("Last result in memory:", memory)
            operator = input("Enter operator (+, -, *, /): ")
            num = float(input("Enter another number: "))

            result = calculate(memory, num, operator)
            print("Result:", result)

            memory = result
            save_history(f"{memory} {operator} {num}", result)

        elif choice == '3':
            view_history()

        elif choice == '4':
            print("Exiting calculator. Bye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
