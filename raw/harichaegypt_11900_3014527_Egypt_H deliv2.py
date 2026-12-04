# Egypt Haricha
# Juicy Joy Vending Machine

TAX_RATE = 0.089

items = {
    "A": ("Glow Getter (Orange-Carrot)", 5.50),
    "B": ("Berry Breeze", 6.00),
    "C": ("Pineapple Mint", 5.00),
    "D": ("Peachy Keen Lemonade", 4.50),
    "E": ("Green Glow", 6.50)
}

cart = {}


def print_menu():
    print("\n================================")
    print("       WELCOME TO JUICY JOY!")
    print("================================")
    print("PLEASE SELECT FROM OUR MENU:\n")
    for choice, (name, price) in items.items():
        print(f"{choice}: {name} - ${price:.2f}")
    print("F: CHECKOUT")
    print("================================")


def get_item_price(new_item):
    return items[new_item][1]


def amount_due(total_price):
    tax = round(total_price * TAX_RATE, 2)
    total = round(total_price + tax, 2)

    print("\n========== YOUR TOTAL ==========")
    print(f"Subtotal:  ${total_price:.2f}")
    print(f"Sales Tax: ${tax:.2f}")
    print(f"Total Due: ${total:.2f}")

    while True:
        try:
            payment = int(input("\nEnter payment in whole dollars: "))
            if payment < 0:
                print("Please enter a positive payment.")
            elif payment < total:
                print("Insufficient payment. Please enter enough money.")
            else:
                return round(payment - total, 2)
        except ValueError:
            print("Invalid payment. Please enter a whole dollar amount.")


def make_change(change_due):
    print("\n========== HERE IS YOUR CHANGE ==========")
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

    print("\nThanks for shopping at Juicy Joy!")
    print("Have a great day!")


def main():
    print_menu()

    while True:
        selection = input("\nEnter your selection: ").strip().upper()

        if selection == "F":
            break
        elif selection in items:
            name = items[selection][0]
            cart[selection] = cart.get(selection, 0) + 1
            print(f"\nYou selected: {name}")

            print("\n========== YOUR SHOPPING CART ==========")
            subtotal = 0
            for item in cart:
                item_name = items[item][0]
                item_price = get_item_price(item)
                quantity = cart[item]
                item_total = item_price * quantity
                subtotal += item_total
                print(f"{quantity} x {item_name} @ ${item_price:.2f} = ${item_total:.2f}")

            print("----------------------------------------")
            print(f"Running Subtotal: ${subtotal:.2f}")
            print_menu()
        else:
            print("Invalid selection. Please choose A, B, C, D, E, or F.")

    if not cart:
        print("\nYour shopping cart is empty.")
        print("Thanks for visiting Juicy Joy!")
        return

    print("\n========== JUICY JOY RECEIPT ==========")
    subtotal = 0
    for item in cart:
        name = items[item][0]
        price = get_item_price(item)
        quantity = cart[item]
        item_total = price * quantity
        subtotal += item_total
        print(f"{quantity} x {name} @ ${price:.2f} = ${item_total:.2f}")

    change = amount_due(subtotal)
    make_change(change)


if __name__ == "__main__":
    main()
