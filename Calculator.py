num1=int(input("Enter your first number= "))
num2=int(input("Enter your second number= "))
print("Choose operations")
print("+ for addition")
print("- for subtraction")
print("* for multiplication")
print("/ for division")


op = input("Enter operation: ")


if op == "+":
    print("Result:", num1 + num2)

elif op == "-":
    print("Result:", num1 - num2)

elif op == "*":
    print("Result:", num1 * num2)

elif op == "/":
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Error: Cannot divide by zero")

else:
    print("Invalid operation")