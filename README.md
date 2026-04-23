🧮 Python CLI Calculator

A simple command-line calculator built with Python that allows users to perform basic arithmetic operations through a menu-driven system.

📌 Overview

This program continuously prompts the user to choose an operation and input numbers, then performs the calculation. It uses loops and exception handling to ensure smooth user interaction and prevent crashes.

⚙️ Features
Menu-based operation selection
Continuous execution using a while loop
Handles invalid inputs using try and except
Prevents division by zero errors
Supports the following operations:
Addition
Multiplication
Division
Subtraction
Exit
🧠 Key Concepts Used
Lists (operations)
Loops (while)
Functions (add, multiply, division, subtract)
Conditional statements (if, elif, else)
Exception handling (ValueError, ZeroDivisionError)
User input handling
▶️ How to Use
Run the Python script.
Select an operation by entering a number (1–5).
Enter two numeric values.
View the result.
Repeat until you choose 5 (Exit).
💻 Example Interaction
operation in 1.Addition
operation in 2.Multiplication
operation in 3.Division
operation in 4.Subtraction
operation in 5.Exit

choose from 1-5: 1
enter a number: 5
enter a number: 3
the total of two numbers is: 8
⚠️ Error Handling
If non-numeric input is entered → prompts user to enter valid digits
If division by zero is attempted → displays "can not divide by zero"
If invalid menu option is selected → displays "invalid option"
