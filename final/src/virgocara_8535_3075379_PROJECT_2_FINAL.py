# --- code cell 0 ---

def print_menu():
    print("\nWelcome to Immunity Boost Station!")
    print("Your health is our priority!")
    print("--------------------------------")
    print("A. Elderberry Gummies - $8.00")
    print("B. Emergen-C Packets - $2.50")
    print("C. Vitamin C Tablets - $5.00")
    print("D. At-Home Flu Test - $12.00")
    print("E. Vitamin D Gummies - $7.50")
    print("F. Hand Sanitizer - $3.00")
    print("G. Checkout")
    print("--------------------------------")


def get_item_price(new_item):
    return products[new_item][1]


def amount_due(total_price):
    tax = round(total_price * tax_rate, 2)
    final_total = round(total_price + tax, 2)

    print("\nSubtotal: $", format(total_price, ".2f"))
    print("Sales Tax: $", format(tax, ".2f"))
    print("Total Due: $", format(final_total, ".2f"))

    payment = 0

    while payment < final_total:
        try:
            money = int(input("Enter payment in whole dollars: $"))

            if money <= 0:
                print("Please enter a positive whole dollar amount.")
                continue

            payment += money

            if payment < final_total:
                print("Insufficient payment.")
                print("Remaining balance: $",
                      format(final_total - payment, ".2f"))

        except ValueError:
            print("Please enter a valid whole dollar amount.")

    print("Total Paid: $", format(payment, ".2f"))
    return round(payment - final_total, 2)


def make_change(change_due):
    cents = round(change_due * 100)

    if cents == 0:
        print("No change due.")
    else:
        print("\nHere is your change: $",
              format(change_due, ".2f"))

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

    print("\nThank you for shopping at Immunity Boost Station!")
    print("Stay healthy and have a great day!")


products = {
    "A": ("Elderberry Gummies", 8.00),
    "B": ("Emergen-C Packets", 2.50),
    "C": ("Vitamin C Tablets", 5.00),
    "D": ("At-Home Flu Test", 12.00),
    "E": ("Vitamin D Gummies", 7.50),
    "F": ("Hand Sanitizer", 3.00)
}

tax_rate = 0.089

cart = {}
subtotal = 0.0

while True:
    print_menu()
    selection = input("Enter your selection: ").upper().strip()

    if selection == "G":
        break

    if selection not in products:
        print("Invalid selection. Please try again.")
        continue

    name = products[selection][0]
    price = get_item_price(selection)

    if selection in cart:
        cart[selection] += 1
    else:
        cart[selection] = 1

    subtotal += price

    print("\nYou selected:", name)
    print("\nHere are your items so far:")
    print("--------------------------------")

    for item, quantity in cart.items():
        item_name = products[item][0]
        item_price = get_item_price(item)
        print(quantity, "x", item_name,
              "@ $", format(item_price, ".2f"),
              "= $", format(quantity * item_price, ".2f"))

    print("--------------------------------")
    print("Subtotal: $", format(subtotal, ".2f"))


if len(cart) == 0:
    print("\nYou did not purchase any items.")
    print("Thank you for visiting Immunity Boost Station!")
else:
    print("\n========== YOUR RECEIPT ==========")

    for item, quantity in cart.items():
        name = products[item][0]
        price = get_item_price(item)
        print(quantity, "x", name,
              "- $", format(quantity * price, ".2f"))

    change = amount_due(subtotal)
    make_change(change)

    print("==================================")

