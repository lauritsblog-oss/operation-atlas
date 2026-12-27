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

for key, value in inventory.items():
    formatted_name = key.replace("_", " ").title()
    print(f"{formatted_name}: {value['quantity']} {value['unit']}")
    