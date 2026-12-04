# --- code cell 0 ---
def print_menu():
    my_menu = {
        "A1": ("💐💖 Darling Valentina Set 💖💐", 86.50),
        "A2": ("🖤💕 Opposites Attract Set 💕🖤", 134.00),
        "B1": ("🌸🪭 Cherry Blossom Set 🪭🌸", 102.00),
        "B2": ("🌊🌺 Summer Fantasy Set 🌺🌊", 164.00),
        "C1": ("🕸️🕷️💜 Shadow Empress Set 💜🕷️🕸️", 123.00),
        "C2": ("🔮🧹🧙🏽‍♀️ Whimsy Witch Set 🧙🏽‍♀️🧹🔮", 183.00),
        "D1": ("⛸️👑 Princess Starfrost Set 👑⛸️", 125.00),
        "D2": ("❄️🌬️ Winter Guardian Set 🌬️❄️", 117.00)
    }
    print("\n================== Ash's Royale High Outfit Shop ==================\n")
    for code, (name, price) in my_menu.items():
        print(f"{code} {name:<25} ${price:.2f}")
    print("Q Checkout\n")
    print("=====================================================================\n")

    return my_menu


def get_item_price(new_item, menu, your_cart, quantity):
    if new_item in menu:
        item_name = menu[new_item][0]
        your_cart[new_item] = item_name
        if new_item in quantity:
            quantity[new_item] += 1
        else:
            quantity[new_item] = 1
        return menu[new_item][1]
    else:
        return None


def print_cart(your_cart, quantity, my_menu):
    """Print a formatted cart with quantity, item name, and price per item."""
    print("\n============================= Your Cart =============================")
    print(f"{'Code':<6} {'Qty':<5} {'Item':<35} {'Price':>8} {'Total':>8}")
    print("=====================================================================")
    for code in your_cart:
        qty = quantity[code]
        name = your_cart[code]
        unit_price = my_menu[code][1]
        line_total = unit_price * qty
        print(f"{code:<6} {qty:<5} {name:<35} ${unit_price:,.2f}   ${line_total:,.2f}")
    print("\n=====================================================================")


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
            balance = final_total
            if payment > balance:
                change = payment - balance
                return change, sales_tax, final_total, payment
            elif payment == balance:
                print("No change is due.")
                return 0, sales_tax, final_total, payment
            elif payment < balance:
                balance -= payment
                print(f"The remaining balance is ${balance:.2f}. Pay the remaining.")
            else:
                print("Insufficient payment. Please try again.\n")
        except ValueError:
            print("Please enter a valid whole dollar amount.\n")


def make_change(change_due):
    if change_due == 0:
        print("\nNo change due. Thank you for shopping with us!")
        return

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

    print("\nThank you for shopping with us! Have a great day, and here is your receipt:\n")


def main():
    your_cart = {}
    quantity = {}
    my_menu = print_menu()
    total_price = 0.0

    while True:
        choice = input("Please select the code to the corresponding set you would like or Q to checkout: ")

        if choice == "Q":
            if total_price == 0.0:
                print("Zero items have been selected.\n")
                continue
            change, sales_tax, final_total, payment = amount_due(total_price)
            make_change(change)

            # Print the final receipt
            print("\n=============== Ash's Royale High Outfit Shop Receipt ===============")
            print_cart(your_cart, quantity, my_menu)
            print(f"\nSubtotal: ${total_price:.2f}")
            print(f"Sales Tax (4%): ${sales_tax:.2f}")
            print(f"Total Due: ${final_total:.2f}")
            print(f"Payment: ${payment:.2f}")
            print(f"Change: ${change:.2f}")
            print("\n=====================================================================\n")
            break

        price = get_item_price(choice, my_menu, your_cart, quantity)

        if price is None:
            print("Invalid selection. Please select an option from our sales list.\n")
            print_menu()
            continue

        item_name = my_menu[choice][0]
        total_price += price

        print(f"{item_name} (${price:.2f}) has been added to your cart.")
        print_cart(your_cart, quantity, my_menu)  # Use the formatted cart function
        print(f"\nYour total is ${total_price:.2f}.\n")
        print_menu()


print("Hello! And welcome to Ash's Roblox Royale High Outfit Shop, filled with all the latest seasonal sets from Royale High.")
if __name__ == "__main__":
    main()

# --- code cell 1 ---

