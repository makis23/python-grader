# --- code cell 0 ---
# Gabrielle Glass
# Project 2 - The Glow Station

# Prices are stored in cents to make counting easier.
ITEMS = {
    1: ("Deodorant", 300),
    2: ("Toothpaste", 250),
    3: ("Rat-Tail Comb", 500),
    4: ("Feminine Pads", 350),
    5: ("Tampons", 350),
    6: ("Lotion", 500),
    7: ("Lip Gloss", 100),
    8: ("Bonnet", 800)
}

SALES_TAX = 0.07 # Atlanta sales tax

def print_menu():
    print("---The Glow Station---")
    for number in ITEMS:
        name, price = ITEMS[number]
        print(f"{number}. {name} - ${price / 100:.2f}")
    print("0. Checkout")

def get_item_price(new_item):
    return ITEMS[new_item][1]

def make_change(change_due):
    if change_due == 0:
        print("No change due.")
    else:
        print("Here is your change:")
        denominations = {
            100: "Dollar bills",
            25: "Quarters",
            10: "Dimes",
            5: "Nickels",
            1: "Pennies"
        }

        for value in denominations:
            count = change_due // value
            change_due = change_due % value
            if count > 0:
                print(f"{denominations[value]}: {count}")

    print("Have a great day!")

def amount_due(total_price):
    tax = round(total_price * SALES_TAX)
    total = total_price + tax
    print(f"Subtotal: ${total_price / 100:.2f}")
    print(f"Sales tax: ${tax / 100:.2f}")
    print(f"Total due: ${total / 100:.2f}")


    while True:
        try:
            payment = int(input("Enter payment in whole dollars: "))
        except ValueError:
            print("Please enter a whole dollar amount.")
            continue

        payment_cents = payment * 100
        if payment_cents >= total:
            return payment_cents - total
        print("Insufficient payment. Enter the full payment amount again.")

def main():
    cart = {}
    subtotal = 0
    print_menu()

    while True:
        try:
            choice = int(input("Choose an item number or enter 0 to check out: "))
        except ValueError:
            print("Please enter a number from the menu.")
            continue

        if choice == 0:
            break
        if choice not in ITEMS:
            print("That item is not on the menu. Try again.")
            continue

        while True:
            try:
                quantity = int(input("How many would you like? "))
                if quantity > 0:
                    break
                else:
                    print("Please enter a whole number greater than 0.")
            except ValueError:
                print("Please enter a whole number greater than 0.")

        if choice not in cart:
            cart[choice] = 0
        cart[choice] += quantity
        subtotal += get_item_price(choice) * quantity

        print(f"Added {quantity} x {ITEMS[choice][0]}.")
        print("Your cart:")
        for item in cart:
            print(f"{cart[item]} x {ITEMS[item][0]}")
        print(f"Running subtotal: ${subtotal / 100:.2f}")
        print_menu()

    if not cart:
        print("Your cart is empty. Have a great day!")
        return

    print("--- Checkout ---")
    change_due = amount_due(subtotal)

    tax = round(subtotal * SALES_TAX)
    total = subtotal + tax
    payment_cents = total + change_due


    print("--- The Glow Station Receipt ---")
    for item in cart:
        quantity = cart[item]
        line_total = get_item_price(item) * quantity
        print(f"{quantity} x {ITEMS[item][0]}: ${line_total / 100:.2f}")


    print(f"Subtotal: ${subtotal / 100:.2f}")
    print(f"Sales tax: ${tax / 100:.2f}")
    print(f"Total: ${total / 100:.2f}")
    print(f"Payment: ${payment_cents / 100:.2f}")
    print("Thank you for shopping at The Glow Station!")
    make_change(change_due)

if __name__ == "__main__":
    main()
