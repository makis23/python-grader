"""The Beauty Bar vending machine - complete project.

Uses 8.9% combined sales tax for Atlanta in Fulton County, Georgia
(October-December 2026). Local rates vary by jurisdiction.
"""

from decimal import Decimal, ROUND_HALF_UP

TAX_RATE = Decimal("0.089")
ITEMS = {
    1: ("Lip Gloss", Decimal("5.00")),
    2: ("Sheet Mask", Decimal("4.00")),
    3: ("Hand Cream", Decimal("6.50")),
    4: ("Satin Scrunchie", Decimal("3.50")),
    5: ("Mini Body Mist", Decimal("8.00")),
}


def print_menu():
    """Show the product menu, including the checkout sentinel."""
    print("\n========= THE BEAUTY BAR =========")
    for number, (name, price) in ITEMS.items():
        print(f"{number}. {name:<18} ${price:.2f}")
    print("0. Checkout")


def get_item_price(new_item):
    """Return the price of a valid menu item."""
    return ITEMS[new_item][1]


def amount_due(total_price):
    """Print totals, accept whole-dollar bills, and return change due."""
    tax = (total_price * TAX_RATE).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    total = total_price + tax
    print(f"\nSubtotal:   ${total_price:.2f}")
    print(f"Sales tax:  ${tax:.2f}")
    print(f"Amount due: ${total:.2f}")

    payment = 0
    while Decimal(payment) < total:
        answer = input("Insert whole dollars (positive integer): $").strip()
        if not answer.isdigit() or int(answer) == 0:
            print("Please enter a positive whole-dollar amount.")
            continue
        payment += int(answer)
        if Decimal(payment) < total:
            remaining = total - Decimal(payment)
            print(f"Insufficient funds. Please insert ${remaining:.2f} more.")

    print(f"Payment received: ${payment:.2f}")
    return Decimal(payment) - total


def make_change(change_due):
    """Dispense change with dollar bills and US coins."""
    cents = int(change_due * 100)
    print(f"\nHere is your change: ${change_due:.2f}")
    if cents == 0:
        print("No change due.")
    else:
        denominations = [
            (2000, "$20 bills"), (1000, "$10 bills"),
            (500, "$5 bills"), (100, "$1 bills"),
            (25, "quarters"), (10, "dimes"),
            (5, "nickels"), (1, "pennies"),
        ]
        for value, label in denominations:
            count, cents = divmod(cents, value)
            if count:
                print(f"  {count} x {label}")
    print("Have a great day!")


def main():
    cart = {}
    print("Welcome to The Beauty Bar - your mini beauty boutique!")

    while True:
        print_menu()
        answer = input("Choose an item (or 0 to checkout): ").strip()
        if not answer.isdigit():
            print("Invalid choice. Enter a menu number from 0 to 5.")
            continue
        choice = int(answer)
        if choice == 0:
            if not cart:
                print("Your cart is empty. Thanks for stopping by!")
                return
            break
        if choice not in ITEMS:
            print("Invalid choice. Please choose a listed item.")
            continue

        cart[choice] = cart.get(choice, 0) + 1
        print(f"Added {ITEMS[choice][0]} to your cart.")
        print("\nCurrent cart:")
        for item_number, quantity in cart.items():
            name, price = ITEMS[item_number]
            print(f"  {name:<18} x {quantity} = ${get_item_price(item_number) * quantity:.2f}")

    subtotal = sum((get_item_price(n) * q for n, q in cart.items()), Decimal("0.00"))
    print("\n========== YOUR RECEIPT ==========")
    for item_number, quantity in cart.items():
        name, price = ITEMS[item_number]
        print(f"{name:<18} {quantity} x ${price:.2f} = ${price * quantity:.2f}")
    change = amount_due(subtotal)
    make_change(change)
    print("Thank you for shopping at The Beauty Bar!")


if __name__ == "__main__":
    main()
