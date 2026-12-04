# --- markdown 0 ---
# # Vending Machine Project
# Kristin Martin
#
# ## Algorithm
#
# **Setup**
#
# 1. Set sales_tax_rate to 0.04.
# 2. Create the items dictionary: letter (A-E) -> [item name, price].
# 3. Set subtotal to 0.00 and create the quantities dictionary with a count of 0 for each item letter.
#
# **print_menu()  [no return value]**
#
# 1. Print the welcome banner.
# 2. For each item letter, print the letter, item name, and price.
# 3. Print the sentinel line: F: FINISHED SHOPPING - CHECKOUT.
#
# **get_item_price(new_item)  [returns a value]**
#
# 1. Look up new_item (the item letter) in the items dictionary.
# 2. Return that item's price.
#
# **amount_due(total_price)  [returns the change due]**
#
# 1. Calculate tax = total_price x sales_tax_rate, rounded to 2 decimal places.
# 2. Calculate final_total = total_price + tax.
# 3. Print the subtotal, the tax, and the total due.
# 4. Repeat until a valid payment is entered:
#     - Ask for a payment in whole dollars.
#     - If the entry is not a whole number, print an error message and ask again.
#     - If the payment is less than final_total, print "Insufficient payment." and ask again.
#     - Otherwise stop repeating.
# 5. Calculate change_due = payment - final_total and return it.
#
# **make_change(change_due)  [no return value]**
#
# 1. Convert change_due to whole cents.
# 2. If the cents are 0, print "No change due." and "Have a great day!", then stop.
# 3. Print "Here is your change:" and the change amount.
# 4. Use division and remainder to find the number of dollars, quarters, dimes, nickels, and pennies, in that order.
# 5. Print the count of each.
# 6. Print "Have a great day!".
#
# **Main program**
#
# 1. Call print_menu().
# 2. Ask the user for a selection and convert it to uppercase.
# 3. While the selection is not F:
#     - If the selection is an item letter:
#     - Get the item's name and call get_item_price(selection).
#     - Add 1 to that item's quantity and add the price to subtotal.
#     - Print the item selected, the items so far, and the running subtotal.
#     - Call print_menu().
#     - Otherwise print an error message and call print_menu().
#     - Ask for the next selection.
# 4. If subtotal is 0, print "No items were selected." and "Have a great day!".
# 5. Otherwise:
#     - Print the receipt (quantity, item name, and price for each item bought).
#     - Call amount_due(subtotal) and save the returned change.
#     - Call make_change(change).

# --- code cell 1 ---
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

# --- code cell 2 ---
def print_menu():
    print()
    print("----------------------------------------")
    print("       WELCOME TO STUDY BREAK VENDING")
    print("----------------------------------------")
    for letter in items:
        print(f"{letter}: {items[letter][0]} - ${items[letter][1]:.2f}")
    print("F: FINISHED SHOPPING - CHECKOUT")
    print("----------------------------------------")

# --- code cell 3 ---
def get_item_price(new_item):
    return items[new_item][1]

# --- code cell 4 ---
def make_change(change_due):
    cents = round(change_due * 100)

    if cents == 0:
        print("No change due.")
        print("Have a great day!")
        return

    print()
    print("Here is your change:")
    print(f"${cents / 100:.2f}")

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

# --- code cell 5 ---
def amount_due(total_price):
    tax = round(total_price * sales_tax_rate, 2)
    final_total = round(total_price + tax, 2)

    print()
    print(f"SUBTOTAL: ${total_price:.2f}")
    print(f"TAX: ${tax:.2f}")
    print(f"TOTAL DUE: ${final_total:.2f}")

    prompt = "Please enter your payment in whole dollars: "

    while True:
        try:
            payment = int(input(prompt))
        except ValueError:
            print()
            print("ERROR: Invalid payment.")
            print("Please enter a whole dollar amount, like 5 or 20.")
            continue

        if payment < final_total:
            print("Insufficient payment.")
            prompt = "Please enter sufficient funds: "
        else:
            break

    change_due = round(payment - final_total, 2)
    return change_due

# --- code cell 6 ---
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

if subtotal == 0:
    print()
    print("No items were selected.")
    print("Have a great day!")
else:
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
