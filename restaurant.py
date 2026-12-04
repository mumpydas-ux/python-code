def show_menu():
    """Displays menu and returns total bill."""
    total = 0
    while True:
        print("Menu:")
        print("1. Burger - 5")
        print("2. Pizza - 8")
        print("3. Salad - 4")
        print("4. Exit Menu")
        choice = input("Select an item: ")
        if choice == "1":
            total += 5
            print("Burger added.")
        elif choice == "2":
            total += 8
            print("Pizza added.")
        elif choice == "3":
            total += 4
            print("Salad added.")
        elif choice == "4":
            print("Order complete. Total bill:", total)
            return
        else:
            print("Invalid choice.")

def main():
    """Runs the restaurant program with customer limit."""
    limit = 3
    customers = 0
    print("=======================================")
    print(" Welcome to our restaurant ")
    print("=======================================")
    while True:
        if customers < limit:
            print("1. New Customer")
            print("2. Exit")
        else:
            print("Customer limit reached.")
            print("2. Exit")
        choice = input("Enter your choice: ")
        if choice == "1" and customers < limit:
            customers += 1
            print("New customer added.")
            print("Total customers:", customers)
            show_menu()
        elif choice == "2":
            print("Exiting the program.")
            break
        else:
            print("Invalid choice or limit reached.")

main()