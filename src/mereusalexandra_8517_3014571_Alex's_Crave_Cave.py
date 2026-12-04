# --- code cell 0 ---
# Project 2 - Deliverable #2
# Alex's Crave Cave
# A few of my favorite snacks. Doritos had to make the list.
snacks = {
    "A": "Cool Ranch Doritos",
    "B": "Chocolate chip muffin tops",
    "C": "Peanut butter granola bar",
    "D": "Berry fruit snacks",
    "E": "Bottled water"
}
prices = {"A": 1.50, "B": 2.00, "C": 1.00, "D": 1.25, "E": 1.00}
tax_rate = 0.04

# Show the menu first so they know what they can pick.
def print_menu():
    print("\nAlex's Crave Cave")
    print("What are you craving today?")
    for letter in snacks:
        print(letter + ".", snacks[letter], "-", f"${prices[letter]:.2f}")
    print("F. Checkout")

# Use their letter to look up the price.
def get_item_price(new_item):
    return prices[new_item]

def make_change(change_due):
    if change_due == 0:
        print("No change due.")
    else:
        print(f"Here is your change: ${change_due:.2f}")
        # I switch to cents here so the coins are easier to count.
        cents = round(change_due * 100)
        coins = {"Dollars": 100, "Quarters": 25, "Dimes": 10,
                 "Nickels": 5, "Pennies": 1}
        for name in coins:
            count = cents // coins[name]
            cents = cents % coins[name]
            if count > 0:
                print(f"{name}: {count}")
    print("Have a fantastic day!")

# Add tax, then see if they put in enough money.
def amount_due(total_price):
    tax = round(total_price * tax_rate, 2)
    total = round(total_price + tax, 2)
    print(f"\nSubtotal: ${total_price:.2f}")
    print(f"Sales tax: ${tax:.2f}")
    print(f"Total due: ${total:.2f}")
    # Keep track of what they put in, even if they need to add more.
    paid = 0
    while paid < total:
        payment = input("How many dollars are you putting in? (C to cancel): ").strip()
        if payment.upper() == "C":
            print("Order canceled.")
            if paid > 0:
                print(f"Refunding ${paid:.2f}.")
                make_change(paid)
            return -1
        # Check for stuff like letters or decimals before using int().
        valid_payment = payment != ""
        for character in payment:
            if character not in "0123456789":
                valid_payment = False
        if valid_payment and int(payment) > 0:
            paid = paid + int(payment)
            if paid < total:
                print(f"Not enough yet. You still owe ${total - paid:.2f}.")
        else:
            print("Use whole dollars, like 1 or 5.")
    return round(paid - total, 2)

def show_items(cart):
    for letter in cart:
        quantity = cart[letter]
        price = get_item_price(letter)
        item_total = quantity * price
        print(f"{quantity} x {snacks[letter]} @ ${price:.2f} = ${item_total:.2f}")

# Start with an empty cart and a total of zero.
cart = {}
subtotal = 0
choice = ""
print_menu()
# Keep taking snack picks until they type F.
while choice != "F":
    choice = input("\nPick a snack (A-E), or type F when you are done: ").strip().upper()
    # If they pick the same snack again, just add one to the count.
    if choice in snacks:
        if choice in cart:
            cart[choice] = cart[choice] + 1
        else:
            cart[choice] = 1
        subtotal = subtotal + get_item_price(choice)
        print(f"Added: {snacks[choice]}")
        print("\nYour cart")
        show_items(cart)
        print(f"Running subtotal: ${subtotal:.2f}")
        print_menu()
    elif choice != "F":
        print("I don't have that one. Pick A-E or type F to check out.")
if subtotal == 0:
    print("No cravings today? Come back soon!")
else:
    change = amount_due(subtotal)
    # Once they pay, show what they bought and give back their change.
    if change >= 0:
        tax = round(subtotal * tax_rate, 2)
        total = round(subtotal + tax, 2)
        paid = total + change
        print("\nDispensing your snacks...")
        print("Alex's Crave Cave receipt")
        show_items(cart)
        print(f"Subtotal: ${subtotal:.2f}")
        print(f"Sales tax: ${tax:.2f}")
        print(f"Total: ${total:.2f}")
        print(f"Amount paid: ${paid:.2f}")
        print(f"Change: ${change:.2f}")
        print("Thanks for stopping by the Crave Cave!")
        make_change(change)

