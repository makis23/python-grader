#Bundles & Pout Vending Machine


#Create Menu

items = {
    "A1": ["16-inch Body Wave Bundle", 65.00],
    "A2": ["18-inch Body Wave Bundle", 75.00],
    "A3": ["Lace Closure", 55.00],
    "B1": ["20-inch Straight Bundle", 85.00],
    "B2": ["22-inch Straight Bundle", 95.00],
    "B3": ["Lace Frontal", 75.00],
    "C1": ["Lip Gloss", 8.00],
    "C2": ["Lip Oil", 10.00],
    "C3": ["Lip Liner", 6.00]
}

cart = {}

subtotal = 0.00

#Display menu
def print_menu():
    print("\n========== BUNDLES & POUT ==========")
    print("       BEAUTY VENDING MACHINE")
    print("===================================")

    for selection, details in items.items():
        print(selection, "-", details[0], "$" + format(details[1], ".2f"))
    print("-----------------------------------")
    print("0 - Checkout")
    print("===================================")


def get_item_price(new_item):
    return items[new_item][1]


#Calculate sales tax and accept payment
def amount_due(total_price):

    tax = round(total_price * 0.04, 2)

    final_total = round(total_price + tax, 2)

    print("\nSubtotal: $", format(total_price, ".2f"))
    print("Sales Tax: $", format(tax, ".2f"))
    print("Total Amount Due: $", format(final_total, ".2f"))

    while True:
        try:
            payment = int(input("\nEnter payment in whole dollars: "))

            if payment < final_total:
                print("Insufficient payment. Please enter enough money.")
            else:
                break
            
        except ValueError:
            print("Invalid payment. Please enter a whole dollar amount.")

    change_due = round(payment - final_total, 2)

    return payment, change_due, tax, final_total


#Calculate and dispense change

def make_change(change_due):

    print("\nHere is your change:")

    change = round(change_due * 100)

    dollars = change // 100
    change = change % 100

    quarters = change // 25
    change = change % 25

    dimes = change // 10
    change = change % 10

    nickels = change // 5
    change = change % 5

    pennies = change

    if change_due == 0:
        print("No change due.")

    else:
        print("Dollars:", int(dollars))
        print("Quarters:", int(quarters))
        print("Dimes:", int(dimes))
        print("Nickels:", int(nickels))
        print("Pennies:", int(pennies))

    print("\nHave a great day!")



print("Welcome to Bundles & Pout!")

print_menu()

# Ask user to select an item
selection = input("Enter your selection: ").upper()

#Accept selections until checkout
while selection != "0":

    if selection in items:

        #Get item name and price
        item_name = items[selection][0]
        item_price = get_item_price(selection)

        print("You selected:", item_name)

        #Add to cart
        if selection in cart:
            cart[selection] += 1
        else:
            cart[selection] = 1

        subtotal += item_price

        #Display updated cart
        print("\nYour Shopping Cart:")

        for item in cart:
            quantity = cart[item]
            price = get_item_price(item)
            item_total = quantity * price

            print(items[item][0],
                  "Quantity:", quantity,
                  "Total: $" + format(item_total, ".2f"))

        print("Running Subtotal: $", format(subtotal, ".2f"))

        print_menu()

    else:
        print("Invalid selection. Please try again.")

    selection = input("Enter another selection or 0 to checkout: ").upper()


#Checkout
if subtotal > 0:

    #Calculate total and accept payment
    payment, change_due, tax, final_total = amount_due(subtotal)

    #Display change
    make_change(change_due)

    #Print final receipt
    print("\n========== RECEIPT ==========")
    print("       BUNDLES & POUT")
    print("-----------------------------")

    for item in cart:
        quantity = cart[item]
        price = get_item_price(item)
        item_total = quantity * price

        print(items[item][0])
        print("Quantity:", quantity)
        print("Price: $" + format(price, ".2f"))
        print("Item Total: $" + format(item_total, ".2f"))
        print("-----------------------------")

    print("Subtotal: $", format(subtotal, ".2f"))
    print("Sales Tax: $", format(tax, ".2f"))
    print("Final Total: $", format(final_total, ".2f"))
    print("Payment: $", format(payment, ".2f"))
    print("Change: $", format(change_due, ".2f"))

    print("=============================")
    print("Thank you for shopping with us!")

else:
    print("No items  selected.")
    print("Thank you for shopping Bundles & Pout!")

