# Boogie & Groove Vinyl Vault - R&B Vinyl Vending Machine
# Location Context: Georgia (Using an 8% combined state & local sales tax rate)
#
# FIX NOTE for Amaya (the uploaded file did not run):
# 1. The body of amount_due was not indented, so Python crashed while loading the file.
# 2. The coin counting sat outside make_change and ran at import, before any change existed.
# 3. print_menu used item[artist] instead of item["artist"].
# 4. The selection was saved as chocice, then the code looked for choice.
# 5. The cart update used cart_quantites; the cart is named cart_quantities.
# 6. The last line was if name == "_main_" instead of if __name__ == "__main__".
# 7. Checkout (6) and exit (7) were nested inside the cart for-loop, so they never ran
#    as menu choices. They are now beside the item selection.
# 8. The receipt printed the payment as "$60.00.00". The extra ".00" is removed.
# Tax is rounded to the cent so the coin count matches the total on the receipt.
# Still to add: a running dollar subtotal on the crate while the customer is still shopping.

inventory = {
    1: {"title": "Hypnos", "artist": "Ravyn Lenae", "price": 24.99},
    2: {"title": "A Seat at the Table", "artist": "Solange", "price": 29.99},
    3: {"title": "Ctrl", "artist": "SZA", "price": 21.99},
    4: {"title": "New Avatar", "artist": "Kelela", "price": 26.50},
    5: {"title": "It Was Good Until It Wasn't", "artist": "Kehlani", "price": 22.50},
}


def print_menu():
    """Prints the vending machine item catalog and options."""
    print("\n" + "=" * 55)
    print("    WELCOME TO THE BOOGIE & GROOVE VINYL VAULT")
    print("=" * 55)
    print("Select an R&B vinyl record to add to your crate:")
    for key, item in inventory.items():
        print(f"[{key}] {item['title']} by {item['artist']} - ${item['price']:.2f}")
    print("[6] Checkout & Finish Shopping")
    print("[7] Cancel / Exit Program")
    print("-" * 55)


def get_item_price(item_key):
    """Returns the price of a selected item based on its menu key."""
    if item_key in inventory:
        return inventory[item_key]["price"]
    return 0.00


def make_change(change_due):
    """Calculates and breaks down change into dollar bills, quarters, dimes, nickels, and pennies."""
    change_due = round(change_due, 2)
    if change_due == 0:
        print("\nExact payment recieved. No change due.")
    else:
        print(f"\nHere is your change: ${change_due:.2f}")
        total_cents = round(change_due * 100)

        dollars = total_cents // 100
        total_cents %= 100

        quarters = total_cents // 25
        total_cents %= 25

        dimes = total_cents // 10
        total_cents %= 10

        nickels = total_cents // 5
        total_cents %= 5

        pennies = total_cents

        print("--- Change Breakdown ---")
        if dollars > 0:
            print(f" Dollar Bills ($1): {dollars}")
        if quarters > 0:
            print(f" Quarters ($0.25): {quarters}")
        if dimes > 0:
            print(f" Dimes ($0.10): {dimes}")
        if nickels > 0:
            print(f" Nickels ($0.05): {nickels}")
        if pennies > 0:
            print(f" Pennies ($0.01): {pennies}")

    print("\nHave a great day and keep the music playing!")


def amount_due(subtotal):
    """Calculates state tax, displays total due, takes whole dollar payment, and returns change due."""
    tax_rate = 0.08  # 8.0%
    tax_amount = round(subtotal * tax_rate, 2)
    grand_total = round(subtotal + tax_amount, 2)

    print("\n" + "=" * 45)
    print("    Checkout Summary")
    print("=" * 45)
    print(f"Subtotal:    ${subtotal:>6.2f}")
    print(f"Sales Tax:    ${tax_amount:>6.2f}")
    print(f"Final Amount Due:    ${grand_total:>6.2f}")
    print("=" * 45)

    while True:
        try:
            payment = int(input("Enter whole dollar amount for payment ($): "))
            if payment < grand_total:
                print(
                    f"Insufficient funds! You provided ${payment}.00, "
                    f"but you still owe at least ${grand_total:.2f}. Please enter sufficient funds."
                )
            else:
                change_due = round(payment - grand_total, 2)
                return change_due, payment, grand_total, tax_amount
        except ValueError:
            print("Invalid input! Please enter a valid whole dollar amount (e.g., 30, 45, 50).")


def run_vending_machine():
    cart_quantities = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}

    while True:
        print_menu()
        user_input = input("Enter your selection (1-7): ")

        try:
            choice = int(user_input)
        except ValueError:
            print("\nInvalid input. Please enter a valid menu number (1-7).")
            continue

        if choice in inventory:
            selected_item = inventory[choice]
            cart_quantities[choice] += 1
            item_price = get_item_price(choice)

            print(
                f"\nSelected item: {selected_item['title']} by {selected_item['artist']} "
                f"(${item_price:.2f})"
            )

            print("--- Current Crate Contents ---")
            item_count = 0
            for k, qty in cart_quantities.items():
                if qty > 0:
                    print(f" {inventory[k]['title']} x {qty} (${inventory[k]['price'] * qty:.2f})")
                    item_count += qty
            print(f"Total items in crate: {item_count}\n")

        elif choice == 6:
            total_items = sum(cart_quantities.values())
            if total_items == 0:
                print("\nYour crate is empty! Please select at least one vinyl before checking out.")
                continue

            subtotal = sum(cart_quantities[k] * inventory[k]["price"] for k in cart_quantities)
            change_due, payment, grand_total, tax_amount = amount_due(subtotal)

            print("\n" + "=" * 50)
            print("    BOOGIE & GROOVE VINYL VAULT - RECEIPT")
            print("=" * 50)
            for k, qty in cart_quantities.items():
                if qty > 0:
                    item_name = inventory[k]["title"]
                    item_total = qty * inventory[k]["price"]
                    print(f" {qty}x {item_name:<26} ${item_total:>6.2f}")
            print("-" * 50)
            print(f"Subtotal:    ${subtotal:>6.2f}")
            print(f"Sales Tax:    ${tax_amount:>6.2f}")
            print(f"Final Amount Due:    ${grand_total:>6.2f}")
            print(f"Payment:    ${payment:>6.2f}")
            print(f"Change Due:    ${change_due:>6.2f}")
            print("=" * 50)

            make_change(change_due)
            break

        elif choice == 7:
            print("\nExiting Boogie & Groove Vinyl Vault. Thank you for visiting!")
            break
        else:
            print("\nError: Invalid menu number. Please select an option between 1 and 7.")


if __name__ == "__main__":
    run_vending_machine()
