def print_menu():
    my_menu = {
    "A1": ("RH Darling Valentina Set", 86.50),
    "A2": ("RH Opposites Attract Set", 134.00),
    "B1": ("RH Cherry Blossom Set", 102.00),
    "B2": ("RH Summer Fantasy Set", 164.00),
    "C1": ("RH Shadow Empress Set", 123.00),
    "C2": ("Whimsy Witch Set", 183.00),
    "D1": ("RH Princess Starfrost Set", 125.00),
    "D2": ("RH Winter Guardian Set", 117.00)
    }
    print("\n==== Ash's Royale High Outfit Shop ====\n")
    for code, (name, price) in my_menu.items():
        print(f"{code} {name:<12} ${price:.2f}")
    print("Q Checkout\n")
    print("=========================================\n")

    return my_menu

def get_item_price(new_item, menu):
    if new_item in menu:
        return menu[new_item][1]
    else:
        return None

def amount_due(total_price):
    sales_tax_rate = 0.04
    sales_tax = total_price * sales_tax_rate
    final_total = total_price + sales_tax

    print(f"\nSubtotal: ${total_price:.2f}")
    print(f"Sales Tax (4%): ${sales_tax:.2f}")
    print(f"Total Due: ${final_total:.2f}")

    while True:
        try:
            payment = int(input("Enter whole dollar amount to pay: $"))
            if payment >= final_total:
                change = payment - final_total
                return change, sales_tax, final_total, payment
            else:
                print("Insufficient payment. Please try again.\n")
        except ValueError:
            print("Please enter a valid whole dollar amount.\n")

def make_change(change_due):
    print(f"\nHere is your change: ${change_due:.2f}")

    remaining = round(change_due * 100)

    dollars = remaining // 100
    cents = remaining % 100

    quarters = cents // 25
    cents %= 25

    dimes = cents // 10
    cents %= 10

    nickels = cents // 5
    cents %= 5

    pennies = cents

    print(f"  Dollars: {dollars}")
    print(f"  Quarters: {quarters}")
    print(f"  Dimes: {dimes}")
    print(f"  Nickels: {nickels}")
    print(f"  Pennies: {pennies}")

    print("\nThank you for shopping with us! Have a great day! Here is your receipt:\n")


def main():
    my_menu = print_menu()
    total_price = 0.0

    while True:
        choice = input("Please select the code to the corresponding set you would like or Q to checkout: ")

        if choice == "Q":
            if total_price == 0:
                print("Zero items have been selected.")
                continue
            change, sales_tax, final_total, payment = amount_due(total_price)
            make_change(change)
            break

        price = get_item_price(choice, my_menu)

        if price is None:
            print("Invalid selection. Please select an option from the our sales list.\n")
            print_menu()
            continue

        item_name = my_menu[choice][0]
        total_price += price
        print(f"{item_name} (${price:.2f}) has been added to your cart.")
        print(f"Your total is ${total_price:.2f}.\n")
        print_menu()
    print("==== Ash's Royale High Outfit Shop ====\n")
    print()
    # Will go back and print out full shopping cart!
    print(f"Subtotal: ${total_price:.2f}")
    print(f"Sales Tax (4%): ${sales_tax:.2f}")
    print(f"Total Due: ${final_total:.2f}")
    print(f"Payment: ${payment:.2f}")
    print(f"Change: ${change:.2f}")
    print("=========================================\n")

print("Hello! And welcome to Ash's Roblox Royale High Outfit Shop, filled with all the latest seasonal sets from Royale High.")
if __name__ == "__main__":
    main()

# Will go back and make the format more cutesy to match the theme of each item.
