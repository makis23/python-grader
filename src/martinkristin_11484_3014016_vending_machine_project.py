# Kristin Martin
# Vending Machine Project

sales_tax_rate = 0.04

items = {
    "A": ["Hot Chips", 2.25],
    "B": ["Chocolate Bar", 1.75],
    "C": ["Granola Bar", 1.50],
    "D": ["Bottled Water", 1.25],
    "E": ["Fruit Snacks", 2.00]
}

def print_menu():
    print()
    print("----------------------------------------")
    print("       WELCOME TO STUDY BREAK VENDING")
    print("----------------------------------------")
    print("A: Hot Chips - $2.25")
    print("B: Chocolate Bar - $1.75")
    print("C: Granola Bar - $1.50")
    print("D: Bottled Water - $1.25")
    print("E: Fruit Snacks - $2.00")
    print("F: FINISHED SHOPPING - CHECKOUT")
    print("----------------------------------------")

def get_item_price(new_item):
    return items[new_item][1]

def make_change(change_due):
    if change_due == 0:
        print("No change due.")
        print("Have a great day!")
        return

    print()
    print("Here is your change:")
    print(f"${change_due:.2f}")

    cents = round(change_due * 100)

    dollars = cents // 100
    cents = cents % 100

    quarters = cents // 25
    cents = cents % 25

    dimes = cents // 10
    cents = cents % 10

    nickels = cents // 5
    cents = cents % 5

    pennies = cents

    print(dollars, "Dollars")
    print(quarters, "Quarters")
    print(dimes, "Dimes")
    print(nickels, "Nickels")
    print(pennies, "Pennies")

    print()
    print("Have a great day!")

def amount_due(total_price):
    tax = total_price * sales_tax_rate
    final_total = total_price + tax

    print()
    print(f"SUBTOTAL: ${total_price:.2f}")
    print(f"TAX: ${tax:.2f}")
    print(f"TOTAL DUE: ${final_total:.2f}")

    payment = int(input("Please enter your payment in whole dollars: "))

    while payment < final_total:
        print("Insufficient payment.")
        payment = int(input("Please enter sufficient funds: "))

    change_due = payment - final_total
    return change_due

subtotal = 0.00

quantities = {
    "A": 0,
    "B": 0,
    "C": 0,
    "D": 0,
    "E": 0
}

print_menu()

selection = input("Selection: ").upper()

while selection != "F":
    if selection in items:
        item_name = items[selection][0]
        item_price = get_item_price(selection)

        quantities[selection] += 1
        subtotal += item_price

        print()
        print("You selected:", item_name)

        print()
        print("Here are your items thus far:")
        print("----------------------------------------")

        for item in quantities:
            if quantities[item] > 0:
                print(
                    f"({quantities[item]}) "
                    f"{items[item][0]} @ "
                    f"${items[item][1]:.2f}"
                )

        print("----------------------------------------")
        print(f"Running subtotal: ${subtotal:.2f}")

        print_menu()
    else:
        print()
        print("ERROR: Invalid selection.")
        print("Please select A, B, C, D, E, or F.")
        print_menu()

    selection = input("Selection: ").upper()

print()
print("----------------------------------------")
print("              YOUR RECEIPT")
print("----------------------------------------")

for item in quantities:
    if quantities[item] > 0:
        print(
            f"({quantities[item]}) "
            f"{items[item][0]} @ "
            f"${items[item][1]:.2f}"
        )

print("----------------------------------------")

change_due = amount_due(subtotal)
make_change(change_due)
