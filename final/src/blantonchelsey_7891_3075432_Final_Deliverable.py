# --- code cell 0 ---
from datetime import datetime

TAX_RATE_PERCENT = 8.9  # sales tax percent

# Menu: letter -> (name, price in cents)
MENU = {
    "A": ("Lipstick", 1850),
    "B": ("Foundation", 1800),
    "C": ("Mascara", 1200),
    "D": ("Eyeshadow Palette", 2200),
    "E": ("Lip Gloss", 900),
}
CHECKOUT = "F"


def format_money(cents):
    """Turn a number of cents into a string like $39.75."""
    return f"${cents // 100}.{cents % 100:02d}"


def print_menu():
    """Print the menu, including the checkout option."""
    print("\n===== MAKEUP VENDING MACHINE =====")
    for letter, (name, price) in MENU.items():
        print(f"{letter}. {name:<18} {format_money(price)}")
    print(f"{CHECKOUT}. Checkout")
    print("==================================")


def get_item_price(new_item):
    """Return the price (in cents) of the item with the given menu letter."""
    return MENU[new_item][1]


def print_cart(cart):
    """Print each item in the cart with its quantity and the running total."""
    print("\nYour cart:")
    running_total = 0
    for letter, quantity in cart.items():
        if quantity > 0:
            name = MENU[letter][0]
            running_total += get_item_price(letter) * quantity
            print(f"  ({quantity}) {name}")
    print(f"Running total: {format_money(running_total)}")


def amount_due(total_price):
    """Print subtotal, tax, and total due. Ask for whole-dollar payment
    until it is valid and large enough. Return the change due in cents."""
    # Tax in cents, rounded to the nearest cent
    tax = (total_price * 89 + 500) // 1000
    total = total_price + tax

    print(f"\nSubtotal:  {format_money(total_price)}")
    print(f"Tax ({TAX_RATE_PERCENT}%): {format_money(tax)}")
    print(f"Total due: {format_money(total)}")

    while True:
        payment_text = input("Enter payment in whole dollars: ").strip()
        if not payment_text.isdigit():
            print("Error: please enter a whole dollar amount.")
            continue
        payment_cents = int(payment_text) * 100
        if payment_cents < total:
            print("Insufficient funds. Please enter enough to cover the total due.")
        else:
            return payment_cents - total


def make_change(change_due):
    """Print the dollars and coins to dispense, a closing message,
    and the current date and time. change_due is in cents."""
    if change_due == 0:
        print("No change due.")
    else:
        print("Here is your change:")
        denominations = [
            ("dollar(s)", 100),
            ("quarter(s)", 25),
            ("dime(s)", 10),
            ("nickel(s)", 5),
            ("penny(ies)", 1),
        ]
        for name, value in denominations:
            count = change_due // value
            change_due = change_due % value
            if count > 0:
                print(f"  {count} {name}")

    print("Have a great day")
    print(datetime.now().strftime("%B %d, %Y  %I:%M %p"))


def main():
    cart = {letter: 0 for letter in MENU}

    while True:
        print_menu()
        selection = input("Select an item letter (or F to checkout): ").strip().upper()

        if selection == CHECKOUT:
            break
        if selection not in MENU:
            print("Error: that is not a valid menu option. Please try again.")
            continue

        cart[selection] += 1
        print(f"You selected: {MENU[selection][0]}")
        print_cart(cart)

    subtotal = 0
    for letter, quantity in cart.items():
        subtotal += get_item_price(letter) * quantity

    if subtotal == 0:
        print("Nothing selected.")
        return

    change_due = amount_due(subtotal)
    make_change(change_due)


main()

