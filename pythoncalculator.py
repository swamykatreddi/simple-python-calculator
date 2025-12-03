import sys

num1 = int(sys.argv[1])
num2 = int(sys.argv[2])
operation = sys.argv[3]

if operation == '+':
    print(f"{num1} + {num2} = {num1 + num2}")
elif operation == '-':
    print(f"{num1} - {num2} = {num1 - num2}")
elif operation == '*':
    print(f"{num1} * {num2} = {num1 * num2}")
elif operation == '/':
    if num2 != 0:
        print(f"{num1} / {num2} = {num1 / num2}")
    else:
        print("Error: Division by zero is not allowed.")
elif operation == '%':
    print(f"{num1} % {num2} = {num1 % num2}")
else:
    print("Error: Invalid operation.")
