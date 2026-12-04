# --- code cell 0 ---


Updated Algorithm
1. Start the program and define the bookstore books, prices, sales tax rate, and quantities.
2. Set the subtotal to zero.
3. Call print_menu() to show available books and the 0 checkout option.
4. Ask the customer to enter a book number.
5. If the selection is a valid book, call get_item_price(new_item) to get its price, increase its quantity, and add the price to the subtotal.
6. Display the selection and updated subtotal, then call print_menu() again.
7. If the selection is invalid, display an error and ask again.
8. Repeat until the customer enters 0 to check out.
9. Display the receipt with each selected book, its quantity, and its price. If no books were selected, show a message and skip payment.
10. Otherwise, call amount_due(total_price) to calculate and display subtotal, sales tax, and final total. Ask for a whole-dollar payment and repeat the prompt until enough money is entered. Return the change due.
11. Call make_change(change_due) to display change in dollars, quarters, dimes, nickels, and pennies, and print “Have a great day!”
12. Print the closing bookstore message and end the program.

# ======================================================
#                    THE LOVE WE GIVE
#            BLACK WOMEN IN ROMANCE BOOKSTORE
# ======================================================
#         Love Stories. Black Voices. Endless Pages.
# ======================================================

# Georgia state sales tax
TAX_RATE = 0.04

# Book titles and prices
books = {
    1: ("Seven Days in June", 15.00),
    2: ("Before I Let Go", 17.00),
    3: ("The Wedding Date", 14.00),
    4: ("Get a Life, Chloe Brown", 16.00),
    5: ("Honey & Spice", 18.00)
}

# Track the quantity purchased for each book
quantities = {
    1: 0,
    2: 0,
    3: 0,
    4: 0,
    5: 0
}


# ======================================================
# FUNCTION 1: PRINT MENU
# ======================================================

def print_menu():
    print("\n" + "*" * 55)
    print("                  THE LOVE WE GIVE")
    print("           BLACK WOMEN IN ROMANCE BOOKS")
    print("*" * 55)
    print("                FIND YOUR NEXT READ")
    print("-" * 55)

    for number in books:
        name, price = books[number]
        print(f"{number}. {name} - ${price:.2f}")

    print("\n0. Checkout")
    print("-" * 55)
    print("     Every great love story starts with a book!")
    print("*" * 55)


# ======================================================
# FUNCTION 2: GET ITEM PRICE
# ======================================================

def get_item_price(new_item):
    return books[new_item][1]


# ======================================================
# FUNCTION 3: CALCULATE AMOUNT DUE AND ACCEPT PAYMENT
# ======================================================

def amount_due(total_price):
    tax = round(total_price * TAX_RATE, 2)
    final_total = round(total_price + tax, 2)

    print("\n" + "=" * 45)
    print("                ORDER SUMMARY")
    print("=" * 45)

    print(f"Subtotal: ${total_price:.2f}")
    print(f"Sales Tax (4%): ${tax:.2f}")
    print(f"Total Due: ${final_total:.2f}")
    print("-" * 45)

    while True:
        try:
            payment = int(input(
                "\nEnter payment in whole dollars: $"
            ))

            if payment < 0:
                print("Invalid payment. Enter a positive amount.")

            elif payment < final_total:
                print("\nInsufficient payment!")
                print(f"Your total is ${final_total:.2f}.")
                print("Please enter sufficient funds.")

            else:
                print(f"\nPayment received: ${payment:.2f}")
                change_due = round(payment - final_total, 2)
                return change_due

        except ValueError:
            print("Invalid payment. Enter whole dollars only.")


# ======================================================
# FUNCTION 4: MAKE CHANGE
# ======================================================

def make_change(change_due):
    print("\n" + "*" * 45)
    print("                 YOUR CHANGE")
    print("*" * 45)

    print(f"\nHere is your change: ${change_due:.2f}")

    if change_due == 0:
        print("No change due.")

    else:

        # Convert change into cents
        cents = round(change_due * 100)

        # Calculate dollars
        dollars = cents // 100
        cents = cents % 100

        # Calculate quarters
        quarters = cents // 25
        cents = cents % 25

        # Calculate dimes
        dimes = cents // 10
        cents = cents % 10

        # Calculate nickels
        nickels = cents // 5
        cents = cents % 5

        # Remaining cents are pennies
        pennies = cents

        print("\n------------- CHANGE BREAKDOWN -------------")
        print("Dollar Bills:", dollars)
        print("Quarters:", quarters)
        print("Dimes:", dimes)
        print("Nickels:", nickels)
        print("Pennies:", pennies)
        print("--------------------------------------------")

    print("\nThank you for shopping at The Love We Give!")
    print("Have a great day!")
    print("Keep reading Black women in romance!")


# ======================================================
# MAIN PROGRAM: SELECT BOOKS AND TRACK PURCHASES
# ======================================================

subtotal = 0

# Display the menu at the start
print_menu()

# Allow customers to purchase multiple books
while True:

    try:
        selection = int(input(
            "\nEnter the number of the book you want "
            "(0 to checkout): "
        ))

        # Checkout option
        if selection == 0:
            print("\nYou have selected checkout.")
            break

        # Check if the book exists
        elif selection in books:

            name = books[selection][0]
            price = get_item_price(selection)

            # Update quantity
            quantities[selection] += 1

            # Update subtotal
            subtotal += price

            print("\n" + "-" * 45)
            print("                GREAT CHOICE!")
            print("-" * 45)
            print("You selected:", name)
            print(f"Book Price: ${price:.2f}")
            print("Quantity Selected:",
                  quantities[selection])
            print(f"Current Subtotal: ${subtotal:.2f}")
            print("-" * 45)

            print("\nWould you like another love story?")

            # Print menu after each selection
            print_menu()

        else:
            print("\nERROR: Invalid selection.")
            print("Please select a number from 0 to 5.")

    except ValueError:
        print("\nERROR: Please enter a valid number.")


# ======================================================
# PRINT CUSTOMER RECEIPT
# ======================================================

print("\n" + "=" * 55)
print("                  THE LOVE WE GIVE")
print("                   BOOK RECEIPT")
print("=" * 55)

# Check whether the customer purchased anything
if subtotal == 0:

    print("\nNo books were purchased.")
    print("Thank you for visiting The Love We Give!")
    print("Come back and find your next love story!")

else:

    total_books = 0

    # Display purchased books and quantities
    for number in quantities:

        if quantities[number] > 0:

            name = books[number][0]
            quantity = quantities[number]
            price = get_item_price(number)
            item_total = quantity * price

            total_books += quantity

            print("\nBook:", name)
            print("Quantity:", quantity)
            print(f"Price Per Book: ${price:.2f}")
            print(f"Item Total: ${item_total:.2f}")

    print("\n" + "-" * 55)
    print("Total Books Purchased:", total_books)
    print("-" * 55)

    # Calculate the total and accept payment
    change_due = amount_due(subtotal)

    # Dispense the customer's change
    make_change(change_due)


# ======================================================
# CLOSING MESSAGE
# ======================================================

print("\n" + "=" * 55)
print("THE END... FOR NOW!")
print("Love Stories. Black Voices.")
print("Endless Pages.")
print("=" * 55)
