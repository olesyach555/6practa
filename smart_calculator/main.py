"""The main entry point for the Smart Calculator application."""
from calculator import Calculator

def main():
    """The main function for the Smart Calculator application."""
    calc = Calculator()
    while True:
        print("1. Calculate")
        print("2. Show history")
        print("3. Clear history")
        print("4. Save history")
        print("5. Load history")
        print("6. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            op = input("Enter operation (+, -, *, /): ")
            result = calc.calculate(a, b, op)
            if result is not None:
                print(f"Result: {result}")
        elif choice == '2':
            for item in calc.history:
                print(item)
        elif choice == '3':
            calc.clear_history()
        elif choice == '4':
            filename = input("Enter filename: ")
            calc.save_history(filename)
        elif choice == '5':
            filename = input("Enter filename: ")
            calc.load_history(filename)
        elif choice == '6':
            break
        else:
            print("Invalid choice")

if __name__ == '__main__':
    main()
