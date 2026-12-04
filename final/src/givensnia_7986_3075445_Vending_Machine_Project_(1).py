# --- code cell 0 ---


MACHINE_NAME = "The Swedish Candy Shop"
TAX_RATE = 0.04          # Georgia state sales tax
SENTINEL = "G"           # checkout option
BORDER = "*-" * 37
LINE = "-" * 75

menu = {
    "A": ("Swedish Fish", 3.00),
    "B": ("Ahlgrens Bilar", 4.00),
    "C": ("BUBS", 2.50),
    "D": ("Katjes", 5.00),
    "E": ("Sockerbitar", 1.75),
    "F": ("Gott & Blandat", 3.50),
}

def print_menu():
    print()
    print(BORDER)
    print(f"Welcome to {MACHINE_NAME} - Swedish Candy Vending Machine")
    print(BORDER)
    print("PLEASE SELECT FROM THE FOLLOWING MENU:")
    for key, (name, price) in menu.items():
        print(f" {key}: {name} - ${price:.2f}")
    print(f" {SENTINEL}: FINISHED SHOPPING - CHECKOUT")
    print(BORDER)


def get_item_price(new_item):
    """Return the price of the item with the given menu key."""
    return menu[new_item][1]


def print_cart(cart, subtotal):
    print("\nHere are your items thus far:")
    print(LINE)
    for key, (name, price) in menu.items():
        if key in cart:
            print(f"({cart[key]}) {name} @ ${price:.2f} each")
    print(LINE)
    print(f"Total: {subtotal:.2f}")


def print_receipt(cart):

    print("\n" + "YOUR SHOPPING BAG".center(75, "-"))
    print(LINE)
    for key, (name, price) in menu.items():
        if key in cart:
            qty = cart[key]
            print(f"({qty}) {name} @ ${price:.2f} each = ${qty * price:.2f}")
    print(LINE)


def amount_due(total_price):

    tax = round(total_price * TAX_RATE, 2)
    total_due = round(total_price + tax, 2)

    print(f"SUBTOTAL  $ {total_price:.2f}")
    print(f"TAX       $ {tax:.2f}")
    print()
    print(f"TOTAL DUE $ {total_due:.2f}")
    print()

    while True:
        payment_text = input("Please enter your payment in whole dollars: ").strip()


        try:
            payment = int(payment_text)
        except ValueError:
            print("ERROR: Please enter a whole dollar amount (for example, 10).")
            continue

        if payment <= 0:
            print("ERROR: Payment must be more than $0.")
        elif payment < total_due:
            print(f"ERROR: Insufficient payment. You still owe at least "
                  f"${total_due - payment:.2f} more. Please enter sufficient funds.")
        else:
            return round(payment - total_due, 2)


def make_change(change_due):

    cents = round(change_due * 100)

    if cents == 0:
        print("\nNo change due.")
    else:
        print("\n" + "Here is your change:".center(75, "-"))
        print(f"${cents / 100:.2f}")

        dollars = cents // 100
        cents = cents % 100
        quarters = cents // 25
        cents = cents % 25
        dimes = cents // 10
        cents = cents % 10
        nickels = cents // 5
        pennies = cents % 5

        if dollars > 0:
            print(f"{dollars} {'Dollar' if dollars == 1 else 'Dollars'}")
        if quarters > 0:
            print(f"{quarters} {'Quarter' if quarters == 1 else 'Quarters'}")
        if dimes > 0:
            print(f"{dimes} {'Dime' if dimes == 1 else 'Dimes'}")
        if nickels > 0:
            print(f"{nickels} {'Nickel' if nickels == 1 else 'Nickels'}")
        if pennies > 0:
            print(f"{pennies} {'Penny' if pennies == 1 else 'Pennies'}")

    print()
    print(BORDER)
    print("Have a great day!")
    print("Tack så mycket! (Thank you very much!)")
    print(BORDER)



def main():
    cart = {}
    subtotal = 0.0

    while True:
        print_menu()
        selection = input("Selection: ").strip().upper()

        if selection == SENTINEL:
            if not cart:
                print("\nYour cart is empty. Please choose at least one item.")
                continue
            break

        if selection in menu:
            name = menu[selection][0]
            print(f"\nYou selected: {name}")
            cart[selection] = cart.get(selection, 0) + 1
            subtotal += get_item_price(selection)
            print_cart(cart, subtotal)
        else:
            print(f"\nERROR: '{selection}' is not a valid option. "
                  f"Please choose A-F, or {SENTINEL} to check out.")


    print_receipt(cart)
    change_due = amount_due(round(subtotal, 2))
    make_change(change_due)


main()


