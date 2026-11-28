try:
    num1 = int(input("enter first number:"))
    num2 = int(input("enter second number:"))
    result = num1 / num2
    print("result:", result)
except ZeroDivisionError:
    print("division by zero is an error")
except ValueError:
    print("please enter valid whole numbers")
except:
    print("wrong input")
else:
    print("no exceptions")
finally:
    print("this will execute no matter what")