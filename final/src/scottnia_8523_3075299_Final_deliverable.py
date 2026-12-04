# --- code cell 0 ---

# Pretty Girl Essentials Vending Machine
# CIS 111 Final Project

# Store the beauty products and their prices
products = {
    "A": ["Lip Gloss", 5.00],
    "B": ["Press-On Nails", 8.50],
    "C": ["Lash Extensions", 12.00],
    "D": ["Edge Control", 6.75],
    "E": ["Beauty Blender", 4.50]
}

# Sales tax for Atlanta, Georgia
tax_rate = 0.089

# Dictionary to keep track of selected items
cart = {}


# Extra Credit Function 1: Print the menu
def print_menu():
    print("\n************************************")
    print("       PRETTY GIRL ESSENTIALS")
    print("        Your Beauty, Your Way!")
    print("************************************")

    for item in products:
        name = products[item][0]
        price = products[item][1]
        print(f"{item}. {name} - ${price:.2f}")

    print("F. Finished Shopping - Checkout")
    print("************************************")


# Extra Credit Function 2: Get item price
def get_item_price(new_item):
    return products[new_item][1]


# Display the shopping cart
def print_cart():
    subtotal = 0

    print("\n--------- YOUR SHOPPING CART ---------")

    for item in cart:
        name = products[item][0]
        price = get_item_price(item)
        quantity = cart[item]
        item_total = price * quantity

        print(f"({quantity}) {name} @ ${price:.2f} = ${item_total:.2f}")
        subtotal += item_total

    print("--------------------------------------")
    print(f"Running Subtotal: ${subtotal:.2f}")

    return subtotal


# Extra Credit Function 3: Calculate amount due
def amount_due(total_price):
    tax = round(total_price * tax_rate, 2)
    total = round(total_price + tax, 2)

    print("\n------------- YOUR RECEIPT -------------")

    for item in cart:
        name = products[item][0]
        price = get_item_price(item)
        quantity = cart[item]
        item_total = price * quantity

        print(f"({quantity}) {name} @ ${price:.2f} = ${item_total:.2f}")

    print("----------------------------------------")
    print(f"Subtotal: ${total_price:.2f}")
    print(f"Sales Tax: ${tax:.2f}")
    print(f"Total Due: ${total:.2f}")

    total_paid = 0

    while total_paid < total:
        try:
            payment = int(input("\nEnter payment in whole dollars: $"))

            if payment <= 0:
                print("Please enter a positive whole dollar amount.")
                continue

            total_paid += payment

            if total_paid < total:
                remaining = round(total - total_paid, 2)
                print("Insufficient payment.")
                print(f"You still owe ${remaining:.2f}")

        except ValueError:
            print("Invalid payment. Please enter whole dollars only.")

    change_due = round(total_paid - total, 2)

    print(f"Total Paid: ${total_paid:.2f}")

    return change_due


# Extra Credit Function 4: Dispense change
def make_change(change_due):
    if change_due == 0:
        print("\nNo change due.")

    else:
        print("\n---------- HERE IS YOUR CHANGE ----------")
        print(f"Change Due: ${change_due:.2f}")

        cents = round(change_due * 100)

        dollars = cents // 100
        cents = cents % 100

        quarters = cents // 25
        cents = cents % 25

        dimes = cents // 10
        cents = cents % 10

        nickels = cents // 5
        pennies = cents % 5

        print(f"Dollars: {dollars}")
        print(f"Quarters: {quarters}")
        print(f"Dimes: {dimes}")
        print(f"Nickels: {nickels}")
        print(f"Pennies: {pennies}")

    print("\n************************************")
    print("Thank you for shopping with us!")
    print("Have a great day!")
    print("************************************")


# Main Program
subtotal = 0

while True:
    print_menu()

    selection = input("Enter your selection: ").upper().strip()

    if selection == "F":
        if len(cart) == 0:
            print("Your cart is empty.")
            print("Thanks for visiting Pretty Girl Essentials!")
            break

        subtotal = print_cart()
        change = amount_due(subtotal)
        make_change(change)
        break

    elif selection in products:
        name = products[selection][0]

        if selection in cart:
            cart[selection] += 1
        else:
            cart[selection] = 1

        print(f"\nYou selected: {name}")
        subtotal = print_cart()

    else:
        print("\nInvalid selection!")
        print("Please choose A, B, C, D, E, or F.")

