
def add_item(menu, item):
    menu.append(item)
    return menu

def remove_item(menu, item):
    if item in menu:
        menu.remove(item)
    else:
        print(f"{item} not found in menu.")
    return menu

def check_item(menu, item):
    return f"{item} is available" if item in menu else f"{item} is not available"


if __name__ == "__main__":
    initial_menu = ["Pizza", "Burger", "Pasta", "Salad"]
    updated_menu = add_item(initial_menu, "Tacos")
    updated_menu = remove_item(updated_menu, "Salad")
    print("Updated menu:", updated_menu)
    print("Availability:", check_item(updated_menu, "Pizza"))
