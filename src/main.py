import datetime
from utils import add, subtract, multiply, divide

def main():
    print("Student Name: Sabbir Hossain")
    print(f"Today's Date: {datetime.date.today()}")
    
    # Calculator demonstrations
    num1, num2 = 10, 5
    print(f"{num1} + {num2} = {add(num1, num2)}")
    print(f"{num1} - {num2} = {subtract(num1, num2)}")
    print(f"{num1} * {num2} = {multiply(num1, num2)}")
    print(f"{num1} / {num2} = {divide(num1, num2)}")

    # Error handling demonstration
    print("\n--- Testing Error Handling ---")
    try:
        print("Attempting to divide 10 by 0...")
        print(f"10 / 0 = {divide(10, 0)}")
    except ValueError as e:
        print(f"Caught expected error: {e}")

if __name__ == "__main__":
    main()
