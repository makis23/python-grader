# --- code cell 0 ---

# Box of Beauty Vending Machine

# Store the five beauty products and their prices.
products = {
    "A": ("Lip Gloss", 5.00),
    "B": ("EOS Lotion", 8.00),
    "C": ("Blush", 6.00),
    "D": ("Foundation", 10.00),
    "E": ("Face Masks", 3.00)
}

# Create an empty shopping cart.
cart = {}
subtotal = 0.00
tax_rate = 0.089


# Extra Credit Function 1: Print the menu.
def print_menu():
    print("\n----- BOX OF BEAUTY MENU -----")
    for letter, item in products.items():
        print(f"{letter}. {item[0]} - ${item[1]:.2f}")
    print("F. Finish Shopping / Checkout")


# Extra Credit Function 2: Return the item's price.
def get_item_price(new_item):
    return products[new_item][1]


# Extra Credit Function 3: Calculate and print change.
def make_change(change_due):
    print(f"\nHere is your change: ${change_due:.2f}")

    # Convert change into cents.
    cents = round(change_due * 100)

    dollars = cents // 100
    cents = cents % 100

    quarters = cents // 25
    cents = cents % 25

    dimes = cents // 10
    cents = cents % 10

    nickels = cents // 5
    pennies = cents % 5

    print("Dollars:", dollars)
    print("Quarters:", quarters)
    print("Dimes:", dimes)
    print("Nickels:", nickels)
    print("Pennies:", pennies)

    print("\nThank you for shopping at Box of Beauty!")
    print("Have a great day!")


# Extra Credit Function 4: Calculate amount due and accept payment.
def amount_due(total_price):
    tax = round(total_price * tax_rate + 0.000001, 2)
    total = round(total_price + tax, 2)

    print(f"\nSubtotal: ${total_price:.2f}")
    print(f"Sales Tax (8.9%): ${tax:.2f}")
    print(f"Total Due: ${total:.2f}")

    while True:
        payment_input = input("Enter payment in whole dollars: ")

        # Check for a valid whole-dollar payment.
        if not payment_input.isdigit():
            print("Invalid payment. Enter a whole dollar amount.")
            continue

        payment = int(payment_input)

        if payment < total:
            print("Insufficient payment. Please enter enough money.")
        else:
            change_due = round(payment - total, 2)

            if change_due == 0:
                print("No change due.")

            return change_due, payment, tax, total


# Start the vending machine.
print("Welcome to Box of Beauty!")

# Allow the customer to select multiple products.
while True:
    print_menu()

    choice = input("\nEnter your selection: ").strip().upper()

    # Checkout option.
    if choice == "F":
        break

    # Check if the selection is valid.
    if choice not in products:
        print("Invalid selection. Please choose A, B, C, D, E, or F.")
        continue

    # Get the selected item's name and price.
    item_name = products[choice][0]
    item_price = get_item_price(choice)

    # Update the quantity in the shopping cart.
    if choice in cart:
        cart[choice] += 1
    else:
        cart[choice] = 1

    # Update the running subtotal.
    subtotal += item_price

    print(f"\nYou selected: {item_name}")

    # Display the updated shopping cart.
    print("\n----- SHOPPING CART -----")
    for item, quantity in cart.items():
        name = products[item][0]
        price = products[item][1]
        item_total = price * quantity

        print(f"{name} x{quantity} - ${item_total:.2f}")

    print(f"Running Subtotal: ${subtotal:.2f}")


# Check whether the shopping cart is empty.
if not cart:
    print("\nYour shopping cart is empty.")

else:
    # Calculate total and accept payment.
    change, payment, tax, total = amount_due(subtotal)

    # Print the final receipt.
    print("\n========== BOX OF BEAUTY RECEIPT ==========")

    for item, quantity in cart.items():
        name = products[item][0]
        price = products[item][1]
        item_total = price * quantity

        print(f"{name} x{quantity} @ ${price:.2f} = ${item_total:.2f}")

    print("-------------------------------------------")
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Sales Tax (8.9%): ${tax:.2f}")
    print(f"Total: ${total:.2f}")
    print(f"Payment Received: ${payment:.2f}")
    print(f"Change Due: ${change:.2f}")
    print("-------------------------------------------")

    # Print the dollar and coin denominations.
    make_change(change)
