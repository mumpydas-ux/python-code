def division(num1, num2):
    return num1 / num2
def addition(num1, num2):
    return num1 + num2
def subtraction(num1, num2):
    return num1 - num2
def multiplication(num1, num2):
    return num1 * num2

try:
    num1 = float(input("enter first number: "))
    num2 = float(input("enter second number: "))
    print("select an operation:")
    print("1. addition")
    print("2. subtraction")
    print("3. multiplication")
    print("4. division")
    choice = input("enter your choice (1/2/3/4):")
    if choice == "1":
        print(f"result: {division(num1, num2)}")
    if choice == "2": 
        print(f"result: {subtraction(num1, num2)}")
    if choice == "3":
        print(f"result: {addition(num1, num2)}")
    if choice == "4":
        print(f"result: {multiplication(num1, num2)}")
except ValueError:
    print("please enter positive numbers.")
except ZeroDivisionError:
    print("division by zero is not allowed.")

  


