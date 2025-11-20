"""A simple calculator with history."""
import os
from operations import add, subtract, multiply, divide

class Calculator:
    """A simple calculator with history."""
    def __init__(self):
        """Initializes the calculator."""
        self.history = []

    def calculate(self, a, b, operation):
        """Performs a calculation and returns the result."""
        result = None
        if operation == '+':
            result = add(a, b)
        elif operation == '-':
            result = subtract(a, b)
        elif operation == '*':
            result = multiply(a, b)
        elif operation == '/':
            if b == 0:
                print("Error: Division by zero!")
                return None
            result = divide(a, b)
        else:
            print("Unknown operation")
            return None

        self.history.append(f"{a} {operation} {b} = {result}")
        return result

    def clear_history(self):
        """Clears the calculation history."""
        self.history = []

    def save_history(self, filename):
        """Saves the calculation history to a file."""
        with open(filename, 'w', encoding="utf-8") as f:
            for item in self.history:
                f.write(item + '\n')

    def load_history(self, filename):
        """Loads the calculation history from a file."""
        if os.path.exists(filename):
            with open(filename, 'r', encoding="utf-8") as f:
                self.history = [line.strip() for line in f.readlines()]
