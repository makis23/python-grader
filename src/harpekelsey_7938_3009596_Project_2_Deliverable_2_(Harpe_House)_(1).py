# --- code cell 0 ---
# HARPE HOUSE FRAGRANCES
# Custom Perfume Vending Machine
# CIS 111 - Project 2, Deliverable 2

import time

TAX_RATE = 0.04

# Bottle sizes and prices
bottles = {
    "1": ("Travel Size", 0.5, 5.00),
    "2": ("Standard Size", 1.7, 10.00),
    "3": ("Signature Size", 3.4, 15.00)
}

# Fragrance notes and prices per ounce
fragrances = {
    1: ("Vanilla", 8.00),
    2: ("Rose", 10.00),
    3: ("Jasmine", 9.00),
    4: ("Sandalwood", 12.00),
    5: ("Lavender", 11.00)
}


# Function to display the bottle menu
def print_menu():

    print("\n\nWELCOME TO HARPE HOUSE FRAGRANCES")

    print("\nChoose your perfume bottle size:")

    print("\n1   - Travel Size (15 ml / 0.5 oz) - $5.00")
    print("2   - Standard Size (50 ml / 1.7 oz) - $10.00")
    print("3   - Signature Size (100 ml / 3.4 oz) - $15.00")

    print("\nDirections: Enter 1, 2, or 3.")


# Function to display fragrance options
def print_fragrance_menu():

    print("\n\nCHOOSE YOUR FRAGRANCE NOTES")

    print("Select up to THREE different fragrance notes.")
    print("You must select at least ONE fragrance.")

    print("\nAvailable Fragrances:")

    for number, fragrance in fragrances.items():
        print(number, "-", fragrance[0],
              "- $" + format(fragrance[1], ".2f"), "per oz")

    print("\nDirections:")
    print("Enter a number from 1 to 5.")
    print("Enter 6 when you are finished selecting fragrances.")


# Function to return the price per ounce
def get_item_price(new_item):

    return fragrances[new_item][1]


# Function to calculate subtotal, tax, total, and payment
def amount_due(total_price):

    tax = total_price * TAX_RATE
    final_total = round(total_price + tax, 2)

    print("\n\nYOUR ORDER TOTAL")

    print("\nSubtotal: $", format(total_price, ".2f"))
    print("Sales Tax: $", format(tax, ".2f"))
    print("Total Amount Due: $", format(final_total, ".2f"))

    print("\nPAYMENT")

    print("Please enter payment in whole dollars.")
    print("Example: Enter 20 for $20.00.")

    while True:

        try:
            payment = int(input("\nEnter payment amount: $"))

            if payment < 0:
                print("\nPayment cannot be negative.")

            elif payment < final_total:
                print("\nInsufficient payment.")
                print("Please enter enough money to complete your purchase.")

            else:
                break

        except ValueError:
            print("\nInvalid entry. Please enter a whole dollar amount.")

    change = round(payment - final_total, 2)

    return payment, tax, final_total, change


# Function to calculate and dispense change
def make_change(change_due):

    print("\n\nYOUR CHANGE")

    if change_due == 0:
        print("\nNo change due.")

    else:
        print("\nHere is your change:")

        cents = round(change_due * 100)

        dollars = cents // 100
        cents = cents % 100

        quarters = cents // 25
        cents = cents % 25

        dimes = cents // 10
        cents = cents % 10

        nickels = cents // 5
        cents = cents % 5

        pennies = cents

        print("\nDollars:", dollars)
        print("Quarters:", quarters)
        print("Dimes:", dimes)
        print("Nickels:", nickels)
        print("Pennies:", pennies)

    print("\nThank you for shopping at Harpe House Fragrances!")
    print("Have a great day!")


# ==========================================
# MAIN PROGRAM
# ==========================================

print("\nWelcome! Let's create a fragrance made just for you.")

print("\nYou will begin by selecting a bottle size.")
print("Next, you will choose your fragrance notes and name your scent.")


# STEP 1: Select bottle size

print_menu()

while True:

    bottle_choice = input("\nEnter your bottle size (1, 2, or 3): ")
    bottle_choice = bottle_choice.strip().upper()

    if bottle_choice in bottles:

        bottle_name = bottles[bottle_choice][0]
        bottle_capacity = bottles[bottle_choice][1]
        bottle_price = bottles[bottle_choice][2]

        print("\nYou selected:", bottle_name)
        print("Bottle capacity:", bottle_capacity, "oz")
        print("Bottle price: $", format(bottle_price, ".2f"))

        break

    else:
        print("\nInvalid selection.")
        print("Please enter 1, 2, or 3.")


# STEP 2: Select fragrance notes

print_fragrance_menu()

selected_fragrance_choices = []
selection_count = 0

while selection_count < 3:

    try:
        selection = int(input("\nEnter your fragrance selection: "))

    except ValueError:
        print("\nInvalid entry. Please enter a menu number.")
        continue

    if selection == 6:

        if selection_count == 0:
            print("\nPlease select at least one fragrance.")
            continue

        break

    if selection not in fragrances:
        print("\nInvalid selection. Please choose a number from 1 to 5.")
        continue

    if selection in selected_fragrance_choices:
        print("\nYou already selected this fragrance.")
        print("Please choose a different fragrance.")
        continue

    fragrance_name = fragrances[selection][0]

    selected_fragrance_choices.append(selection)
    selection_count += 1

    print("\nAdded to your custom blend:", fragrance_name)
    print("Fragrance selections:", selection_count, "out of 3")

    if selection_count < 3:
        print_fragrance_menu()

    else:
        print("\nYou have reached the maximum of three fragrance notes.")


# STEP 3: Enter the amount of each fragrance

print("\n\nCUSTOM FRAGRANCE BLENDING")

print("\nYour bottle capacity is", bottle_capacity, "oz.")

print("Enter the amount of each fragrance in ounces.")
print("Each fragrance amount must be greater than 0.")
print("Your combined amounts must equal your full bottle size.")

while True:

    selected_notes = {}
    total_amount = 0

    for number in selected_fragrance_choices:

        fragrance_name = fragrances[number][0]

        while True:

            try:
                amount = float(input(
                    "\nEnter the amount of " + fragrance_name + " in oz: "
                ))

                if amount <= 0:
                    print("\nAmount must be greater than 0.")

                else:
                    selected_notes[number] = amount
                    total_amount += amount
                    break

            except ValueError:
                print("\nInvalid entry. Please enter a number.")

    total_amount = round(total_amount, 4)

    if total_amount < bottle_capacity:

        print("\nYour fragrance blend does not fill the bottle.")
        print("Current amount:", total_amount, "oz")
        print("Amount still needed:",
              round(bottle_capacity - total_amount, 4), "oz")

        print("\nPlease enter your fragrance amounts again.")

    elif total_amount > bottle_capacity:

        print("\nYour fragrance blend exceeds the bottle size.")
        print("Current amount:", total_amount, "oz")
        print("Bottle capacity:", bottle_capacity, "oz")

        print("\nPlease enter your fragrance amounts again.")

    else:

        print("\nYour fragrance amounts are correct!")
        break


# STEP 4: Name the custom fragrance

print("\n\nNAME YOUR SIGNATURE SCENT")

print("\nNow it's time to name your custom fragrance!")

print("Your fragrance name will appear on your bottle label and receipt.")

while True:

    scent_name = input("\nEnter the name of your custom fragrance: ")

    scent_name = scent_name.strip()

    if scent_name == "":
        print("\nPlease enter a name for your fragrance.")

    else:
        break


print("\nYour signature scent is:", scent_name)


# STEP 5: Design the custom fragrance

print("\n\nYour Harpe fragrance is being designed...")

time.sleep(3)

print("\nYOUR CUSTOM FRAGRANCE")

print("\nSignature Scent:", scent_name)
print("Bottle:", bottle_name)
print("Bottle Capacity:", bottle_capacity, "oz")

subtotal = bottle_price

print("\nYour fragrance blend:")

for number, amount in selected_notes.items():

    name = fragrances[number][0]
    price = get_item_price(number)

    fragrance_cost = amount * price
    subtotal += fragrance_cost

    print("\n", name, "-", amount, "oz")
    print("Price per oz: $", format(price, ".2f"))
    print("Fragrance cost: $", format(fragrance_cost, ".2f"))

print("\nTotal fragrance used:", total_amount, "oz")


# STEP 6: Calculate payment and change

payment, tax, final_total, change = amount_due(subtotal)


# STEP 7: Display custom scent message

print("\n\nEnjoy your custom Harpe Scent!")

time.sleep(2)


# STEP 8: Print itemized receipt

print("\n\nHARPE HOUSE FRAGRANCES")
print("CUSTOM PERFUME RECEIPT")

print("\nSignature Scent:", scent_name)

print("\nBottle Details:")
print("Bottle:", bottle_name)
print("Bottle Size:", bottle_capacity, "oz")
print("Bottle Price: $", format(bottle_price, ".2f"))

print("\nCUSTOM FRAGRANCE BLEND")

for number, amount in selected_notes.items():

    name = fragrances[number][0]
    price = get_item_price(number)
    fragrance_cost = amount * price

    print("\n", name, "-", amount, "oz")
    print("Cost: $", format(fragrance_cost, ".2f"))

print("\nORDER SUMMARY")

print("Fragrance Total: $",
      format(subtotal - bottle_price, ".2f"))

print("Bottle Price: $", format(bottle_price, ".2f"))

print("Subtotal: $", format(subtotal, ".2f"))

print("Sales Tax: $", format(tax, ".2f"))

print("Total Due: $", format(final_total, ".2f"))

print("Payment Received: $", format(payment, ".2f"))

print("Change Due: $", format(change, ".2f"))


# STEP 9: Display custom bottle label

print("\n\nYOUR CUSTOM BOTTLE LABEL")

print("\nHARPE HOUSE FRAGRANCES")
print(scent_name)
print("A signature scent made just for you!")


# STEP 10: Dispense change and close program

make_change(change)
