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
            print(f" New quantity of {resource}: {inventory[resource]['quantity']} {inventory[resource]['unit']}")
        else:
            print("Invalid amount, only positive amounts allowed.")
    else:
        print(f"Resource {resource} not found in inventory.")


add_resource(inventory, "water", 500)
add_resource(inventory, "water", -500)
add_resource(inventory, "water", 0)
add_resource(inventory, "gold", 500)

display_inventory(inventory)
