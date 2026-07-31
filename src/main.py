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

if __name__ == "__main__":
    main()
