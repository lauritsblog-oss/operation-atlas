inventory = {
    "water": {
        "quantity": 5000,
        "unit": "L"
    },
    "food": {
        "quantity": 2500,
        "unit": "Units"
    },
    "fuel": {
        "quantity": 3000,
        "unit": "L"
    },
    "spare_parts": {
        "quantity": 100,
        "unit": "Units"
    },
}


def display_inventory(inventory):
    for key, value in inventory.items():
        formatted_name = key.replace("_", " ").title()
        print(f"{formatted_name}: {value['quantity']} {value['unit']}")
display_inventory(inventory)


def add_resource(inventory, resource, amount):
    if resource in inventory:
        if amount > 0:
            inventory[resource]["quantity"] += amount
            print(f"New quantity of {resource}: {inventory[resource]['quantity']} {inventory[resource]['unit']}")
        else:
            print("Invalid amount, only positive amounts allowed.")
    else:
        print(f"Resource {resource} not found in inventory.")



def remove_resource(inventory, resource, amount):
    if resource not in inventory:
        print("Resource not found")
        return
    
    if amount <= 0:
        print("Invalid amount, only positive amounts allowed")
        return

    if amount > inventory[resource]["quantity"]:
        print("Can't exceed amount in inventory.")
        return
    
    inventory[resource]["quantity"] -= amount            
    print(f"New quantity of {resource}: {inventory[resource]["quantity"]} {inventory[resource]["unit"]}")   

def search_resource(inventory, resource):
    if resource not in inventory:
        print(resource, "Not found in inventory")
        return
    formatted_name = resource.replace("_", " ").title()

    print(f"Resource: {formatted_name}")
    print(f"Quantity: {inventory[resource]["quantity"]}")
    print(f"Unit: {inventory[resource]["unit"]}")
