Simple Python Calculator 🧮
📄 Description

This is a simple Python program that performs basic arithmetic operations — addition, subtraction, multiplication, and division — based on user input.

The program:

Takes two numbers as input (a and b)

Asks the user to choose an operation (+, -, *, /)

Displays the result of the chosen operation

⚠️ Note: The current version contains a small bug — multiplication (*) and division (/) operations are using the wrong calculations. See the Bug Fix section below for details.

💻 Usage
Run the Program
python calculator.py

Example Input and Output
enter the first number :- 5
enter the second number :- 3
enter the choice +,-,*,/  :- +
5 + 3 :- 8

🐞 Bug Fix (Optional)

There are small mistakes in the multiplication and division conditions.
Here’s the corrected version of the script:

a = int(input("enter the first number :- "))
b = int(input("enter the second number :- "))
choice = input("enter the choice +,-,*,/  :- ")

if choice == "+":
    print(a, "+", b, ":-", a + b)
elif choice == "-":
    print(a, "-", b, ":-", a - b)
elif choice == "*":
    print(a, "*", b, ":-", a * b)
elif choice == "/":
    if b != 0:
        print(a, "/", b, ":-", a / b)
    else:
        print("Division by zero is not allowed.")
else:
    print("Invalid choice")

🧠 Features

Supports +, -, *, / operations

Simple command-line interface

Handles invalid input gracefully
