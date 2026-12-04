# Egypt Haricha
# Juicy Joy Vending Machine

TAX_RATE = 0.089

# Store the drink names and prices in a dictionary.
items = {
    "A": ("Glow Getter (Orange-Carrot)", 5.50),
    "B": ("Berry Breeze", 6.00),
    "C": ("Pineapple Mint", 5.00),
    "D": ("Peachy Keen Lemonade", 4.50),
    "E": ("Green Glow", 6.50)
}

# Store the quantity of each drink selected by the customer.
cart = {}


# Extra-credit function: display the menu.
def print_menu():
    print("\n========================================")
    print("           WELCOME TO JUICY JOY!")
    print("========================================")
    print("PLEASE SELECT FROM THE FOLLOWING MENU:\n")

    for choice, (name, price) in items.items():
        print(f"{choice}: {name} - ${price:.2f}")

    print("F: FINISHED SHOPPING - CHECKOUT")
    print("========================================")


# Extra-credit function: return the price of a selected item.
def get_item_price(new_item):
    return items[new_item][1]


# Extra-credit function: calculate the total and collect payment.
def amount_due(total_price):
    tax = round(total_price * TAX_RATE, 2)
    total = round(total_price + tax, 2)

    print("\n========================================")
    print(f"SUBTOTAL:  ${total_price:.2f}")
    print(f"SALES TAX: ${tax:.2f}")
    print(f"TOTAL DUE: ${total:.2f}")
    print("========================================")

    while True:
        try:
            payment = int(input("\nPlease enter your payment in whole dollars: "))

            if payment < 0:
                print("Please enter a positive payment amount.")
            elif payment < total:
                print("Insufficient payment. Please enter enough money.")
            else:
                change = round(payment - total, 2)
                return change

        except ValueError:
            print("Invalid entry. Please enter a whole dollar amount.")


# Extra-credit function: calculate and display change.
def make_change(change_due):
    print("\n============== HERE IS YOUR CHANGE: ==============")
    print(f"Change returned: ${change_due:.2f}")

    cents = round(change_due * 100)

    if cents == 0:
        print("No change due.")
    else:
        denominations = [
            ("Dollars", 100),
            ("Quarters", 25),
            ("Dimes", 10),
            ("Nickels", 5),
            ("Pennies", 1)
        ]

        for name, value in denominations:
            number = cents // value
            cents = cents % value

            if number > 0:
                print(f"{number} {name}")

    print("\nTHANK YOU FOR SHOPPING AT JUICY JOY!")
    print("Have a great day!")


# Main program
def main():
    print_menu()

    # Continue accepting selections until the customer checks out.
    while True:
        selection = input("\nSelection: ").strip().upper()

        if selection == "F":
            break

        elif selection in items:
            item_name = items[selection][0]
            cart[selection] = cart.get(selection, 0) + 1

            print(f"\nYou selected: {item_name}")

            # Display the updated shopping cart and running subtotal.
            print("\nHere are your items thus far:")
            print("----------------------------------------")

            subtotal = 0

            for item in cart:
                name = items[item][0]
                price = get_item_price(item)
                quantity = cart[item]
                item_total = price * quantity
                subtotal += item_total

                print(
                    f"({quantity}) {name} "
                    f"@ ${price:.2f} each"
                )

            print("----------------------------------------")
            print(f"Running Subtotal: ${subtotal:.2f}")

            # Display the menu again after each valid purchase.
            print_menu()

        else:
            print("Invalid selection. Please choose A, B, C, D, E, or F.")

    # Do not continue to payment if the customer did not select anything.
    if len(cart) == 0:
        print("\nYour shopping cart is empty.")
        print("Thank you for visiting Juicy Joy!")
        return

    # Display the final itemized receipt.
    print("\n============== JUICY JOY RECEIPT ==============")

    subtotal = 0

    for item in cart:
        name = items[item][0]
        price = get_item_price(item)
        quantity = cart[item]
        item_total = price * quantity
        subtotal += item_total

        print(
            f"({quantity}) {name} "
            f"@ ${price:.2f} each = ${item_total:.2f}"
        )

    # Calculate tax, total due, and collect sufficient payment.
    change = amount_due(subtotal)

    # Dispense the correct dollars and coins.
    make_change(change)


if __name__ == "__main__":
    main()
