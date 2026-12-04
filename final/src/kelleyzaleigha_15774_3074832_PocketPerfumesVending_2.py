# --- code cell 0 ---

# ✨ Pocket Perfumes Vending Machine ✨

# Perfume names and prices (prices are in cents)
perfumes = {
    "1": ("Vanilla", 1200),
    "2": ("Coconut", 1500),
    "3": ("Rose", 1800),
    "4": ("Lavender", 1300),
    "5": ("Sweet Pea", 1600)
}

# Georgia state sales tax rate
sales_tax = 0.04


# Function to print the menu
def print_menu():
    print("\n✨ Welcome to Pocket Perfumes! ✨")
    print("-------- PERFUME MENU --------")

    for number in perfumes:
        name = perfumes[number][0]
        price = perfumes[number][1] / 100
        print(number + ". " + name + " - $" + format(price, ".2f"))

    print("0. ✨ Checkout ✨")


# Function to return an item's price
def get_item_price(new_item):
    return perfumes[new_item][1]


# Function to print the whole shopping cart
def print_cart(quantities):

    print("\n-------- YOUR CART --------")

    total = 0

    for item in quantities:
        if quantities[item] > 0:
            price = 0

            for number in perfumes:
                if perfumes[number][0] == item:
                    price = perfumes[number][1]

            item_total = price * quantities[item]
            total = total + item_total

            print(item + " x " + str(quantities[item]) +
                  " - $" + format(item_total / 100, ".2f"))

    print("---------------------------")
    print("Total: $" + format(total / 100, ".2f"))


# Function to calculate subtotal, tax, total, and change
def amount_due(total_price):

    tax = round(total_price * sales_tax)
    final_total = total_price + tax

    print("\n-------- TOTAL --------")
    print("Subtotal: $" + format(total_price / 100, ".2f"))
    print("Sales Tax: $" + format(tax / 100, ".2f"))
    print("Amount Due: $" + format(final_total / 100, ".2f"))

    # Accept payment in whole dollars
    while True:
        try:
            payment = int(input("\nEnter payment in whole dollars: "))

            if payment < 0:
                print("Please enter a valid payment.")
            elif payment * 100 < final_total:
                print("Insufficient payment. Please enter enough money.")
            else:
                change_due = (payment * 100) - final_total
                return change_due

        except ValueError:
            print("Please enter a whole dollar amount.")


# Function to calculate and dispense change
def make_change(change_due):

    if change_due == 0:
        print("\nNo change due.")

    else:
        print("\nHere is your change:")

        denominations = [
            ("$100 bills", 10000),
            ("$50 bills", 5000),
            ("$20 bills", 2000),
            ("$10 bills", 1000),
            ("$5 bills", 500),
            ("$1 bills", 100),
            ("Quarters", 25),
            ("Dimes", 10),
            ("Nickels", 5),
            ("Pennies", 1)
        ]

        for name, value in denominations:
            amount = change_due // value

            if amount > 0:
                print(str(amount) + " " + name)

            change_due = change_due % value

    print("\nThank you for shopping at Pocket Perfumes! 💗")
    print("Have a great day!")


# Main program

# Keep track of quantities purchased
quantities = {
    "Vanilla": 0,
    "Coconut": 0,
    "Rose": 0,
    "Lavender": 0,
    "Sweet Pea": 0
}

subtotal = 0

# Display the menu at the start
print_menu()

# Allow the customer to select multiple items
while True:

    selection = input("\nEnter the number of the perfume you want (0 to checkout): ")

    # Check if the customer wants to checkout
    if selection == "0":
        break

    # Check if the selection is valid
    elif selection in perfumes:

        perfume_name = perfumes[selection][0]
        price = get_item_price(selection)

        # Update quantity and subtotal
        quantities[perfume_name] = quantities[perfume_name] + 1
        subtotal = subtotal + price

        print("\nYou selected:", perfume_name)
        print("Price: $" + format(price / 100, ".2f"))

        # Display the whole cart after each selection
        print_cart(quantities)

        # Display the menu again
        print_menu()

    else:
        print("Invalid selection. Please choose an item from the menu.")
        print_menu()


# Print receipt
if subtotal == 0:
    print("\nYou did not select any perfumes.")
    print("Thank you for visiting Pocket Perfumes!")

else:
    print("\n========== RECEIPT ==========")

    # Display each item, quantity, and price
    print_cart(quantities)

    # Calculate amount due and accept payment
    change = amount_due(subtotal)

    # Dispense change
    make_change(change)

