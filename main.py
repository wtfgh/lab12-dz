import sys
from config import APP_NAME, APP_VERSION, OPERATIONS
from utils import validate_numbers, format_result, get_operation_symbol
import colorama
from colorama import Fore, Style

colorama.init()

#функции
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

#основная
def main():
    print(f"{Fore.GREEN}=== {APP_NAME} v{APP_VERSION} ==={Style.RESET_ALL}")
    print(f"{Fore.YELLOW}Supported operations: add, subtract, multiply, divide{Style.RESET_ALL}")
    
    while True:
        try:
            operation = input("\nEnter operation (or 'exit' to exit): ").lower()
            
            if operation == 'exit':
                print(" Goodbye! ")
                break
                
            if operation not in OPERATIONS:
                print("Invalid operation. Please try again.")
                continue
            
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            
            if operation == 'add':
                result = add(a, b)
            elif operation == 'subtract':
                result = subtract(a, b)
            elif operation == 'multiply':
                result = multiply(a, b)
            elif operation == 'divide':
                result = divide(a, b)
            
            # Display result
            symbol = get_operation_symbol(operation, OPERATIONS)
            print(f"{Fore.CYAN}{format_result(symbol, a, b, result)}{Style.RESET_ALL}")
            
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()