from inventory import display_inventory, add_resource, remove_resource, inventory 
def display_menu():
    print("========= OPERATION ATLAS =========")

    print("1. View inventory")
    print("2. Add resources")
    print("3. Remove resources")
    print("4. Exit")


while True:
    display_menu()
    choice = input("Choose an option: ")
    if choice == "1":
        display_inventory(inventory)
    elif choice == "2":
        resource = input("Enter resource: ").lower()
        amount = int(input("Enter amount: "))
        
        try:
            age = int(input("Enter your age: "))
        except ValueError:
            print("Please enter a valid number.")
        continue    
        
        add_resource(inventory, resource, amount)
    elif choice == "3":
        resource = input("Enter resource: ").lower()
        amount = int(input("Enter amount: "))
        remove_resource(inventory, resource, amount)
    elif choice == "4":
        break
    else:
        print("Invalid option")

