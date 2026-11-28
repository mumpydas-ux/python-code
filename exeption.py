try:
   number = int(input("enter a number:"))
   print("you entered:", number)
except ValueError as ex:
   print("that wasnt a valid number")
   print("error:", ex)