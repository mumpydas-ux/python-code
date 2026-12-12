print("grocery supemarket")

customers = 0
customers_served = 0

while True:
    print("1. new customer")
    print("2. serve customer")
    print("3. exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        customers += 1
        print("New customer added. Total customers:", customers)
    elif choice == "2":
        if customers > 0:
            customers_served += 1
            customers -= 1
            print("Customer served. Total customers served:", customers_served)
        else:
            print("No customers to serve.")
    elif choice == "3":
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")

if customers_served > 0:
    print("Total customers served:", customers_served)
elif customers == 0:
    print("No customers were served.")
else:
    print("choice was not valid.")