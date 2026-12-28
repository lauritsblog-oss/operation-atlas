from inventory import display_inventory, add_resource, remove_resource, search_resource, inventory 
def display_menu():
    print("========= OPERATION ATLAS =========")

    print("1. View inventory")
    print("2. Add resources")
    print("3. Remove resources")
    print("4. Search resource")
    print("5. Exit")

def get_resource_input():
    resource = input("What type of resource?").lower().strip()
    

    while True:
        try:
            amount = int(input("Enter amount: "))
            return resource, amount
        except ValueError:
            print("Invalid amount, only whole numbers")


while True:
    display_menu()
    choice = input("Choose an option: ")
    if choice == "1":
        display_inventory(inventory)

    elif choice == "2":
        resource, amount = get_resource_input()
        add_resource(inventory, resource, amount)

    elif choice == "3":
        resource, amount = get_resource_input()
        remove_resource(inventory, resource, amount)

    elif choice == "4":
        resource = input("Enter resource: ").lower().strip()
        search_resource(inventory, resource)

    elif choice == "5":
        break
    
    else:
        print("Invalid option")

