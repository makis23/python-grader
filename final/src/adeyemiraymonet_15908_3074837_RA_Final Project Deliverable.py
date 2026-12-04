"""
Name: Raymonet Adeyemi
Date: 11/8/2026
Class: SCIS 111 - 05
Assignment: Final Project Deliverable 2 - Vending Machine
"""
#1) import random choice library for generating a bonus pass later on
import random

#2) set up sales tax rate (6%)
sales_tax = 0.06

#3) Establish vending machine options, corresponding prices, and corresponding quantities
show_options = ["A", "B", "C", "D", "E", "F"]

tv_shows = [
    "Martin (30-Day Pass)",
    "Abbott Elementary (30-Day Pass)",
    "A Different World (30-Day Pass)",
    "Insecure (30-Day Pass)",
    "Moesha (30-Day Pass)",
    "Fresh Prince of Bel-Air (30-Day Pass)",
]

prices = [15.00, 25.00, 35.00, 25.00, 20.00, 35.00]
quantities = [0, 0, 0, 0, 0, 0]

#4) Establish functions for each element of the vending machine choice

#Display the vending machine menu
def print_menu():
    print("Welcome to the For The Culture!\n")
    print("Please select from the following menu: ")
    for i in range(len(show_options)): #loop through each item
        print(f"{show_options[i]}: {tv_shows[i]} - {prices[i]:.2f}") #print each letter, show, and price
    print("G: Finishing Shopping - Checkout\n")

#Return the price of the selected item/letter
def get_item_price(new_item):
    letter = show_options.index(new_item)
    return prices[letter]

#Calculate the amount due for the selected item(s) and takes users' payment
def amount_due(total_price):
        tax = round(total_price * sales_tax, 2)
        final_total = round(total_price + tax, 2)

        print(f"Subtotal: ${total_price:7.2f}")
        print(f"Tax (6%): ${tax:7.2f}")
        print(f"Total Due: ${final_total:7.2f}")

        #loop through until the payment is fully made
        while True:
            input_payment = input("Please enter your payment in whole dollars: ").strip()

            if not input_payment.isdigit(): #checks if the input is or is not a whole number
                print("Invalid input. Please enter whole dollar bills only.")
                continue

            input_payment = int(input_payment) #converts input to integer

            if input_payment < final_total: #check if the amount given was enough
                print(f"Insufficient Funds! Only provided ${input_payment:.2f}\n")
                print(f"Total: ${final_total:.2f}")
                print("Please enter sufficient funds.\n")
            else:
                return input_payment - final_total #returns the amount of change due

#Calculates the amount of change due to the user in dollars and coinc
def make_change(change_due):
    print("Here is your change: ")
    print(f"Total Change: ${change_due:.2f}")

    #if/else statements to check if exact cash was paid or if change is due
    if change_due == 0:
        print("No change due.")
    else:
        cents = int(round(change_due * 100)) #converts dollars to cents

        dollars = cents // 100 #calculate dollar bills
        cents %= 100 #remainder after dollars

        quarters = cents // 25 #calculate quarters
        cents %= 25

        dimes = cents // 10 #calculate dimes
        cents %= 10

        nickels = cents // 5 #calculate nickels
        cents %= 5

        pennies = cents #any remaining cents are pennies

        if dollars > 0: #check if dollars were dispensed or not
            print(f"  {dollars} Dollars")
        if quarters > 0:
            print(f"  {quarters} Quarters")
        if dimes > 0:
            print(f"  {dimes} Dimes")
        if nickels > 0:
            print(f"  {nickels} Nickels")
        if pennies > 0:
            print(f"  {pennies} Pennies\n")

    #print out thank you/confirmation message
    print("Your digital pass activation codes have been confirmed!")
    print("Thank you for shopping with For the Culture! Have a great day!")


#5) Main Program Execution

subtotal = 0.0 #initialize running subtotal to 0

#loop through selections
while True:
    print_menu()
    user_selection = input("Selection (uppercase letter): ").strip()

    if user_selection == "G":
        if sum(quantities) == 0:
            print("Your cart is empty. Thank you for stopping by!")
            exit() #terminate program
        break

    if user_selection in show_options:
        selected_item = show_options.index(user_selection)
        quantities[selected_item] +=1
        subtotal += get_item_price(user_selection)

        print(f"Added: {tv_shows[selected_item]} (${prices[selected_item]:.2f})")

        #Display updated shopping cart
        print("Here are your selected items: ")
        for i in range(len(show_options)):
            if quantities[i] > 0:
                print(f"({quantities[i]})  {tv_shows[i]}: ${prices[i]:.2f}")
        print(f"Total: ${subtotal:.2f}\n")
    else:
        print(f"{user_selection} is not a valid option. Please enter A-F or G to checkout.\n")

# Check for the bonus pass if the user purchased 3 or more passes
total_passes = sum(quantities)  # count the amount of passes they selected

bonus_show = None

if total_passes >= 3:  # check if 3 or more passes were puchased
    bonus_show = random.choice(tv_shows)  # randomly select a free pass
    print("\n PROMOTION APPLIED: You purchased 3+ passes!\n")
    print(f"You earned a FREE pass to watch: {bonus_show}")

# Display their receipt
print("Your Shopping Bag: ")
for i in range(len(show_options)):
    if quantities[i] > 0: #making sure they purchased a pass
        print(f"  ({quantities[i]}) {tv_shows[i]}: ${prices[i]:.2f} per pass")  #display pass details

if bonus_show:  # display free pass if earned
    print(f"  (1) FREE BONUS PASS: {bonus_show}: $0.00")  # print bonus line item

# Process the users payment and dispense their change
change = amount_due(subtotal)  # call amount_due to collect payment and get change
make_change(change)  # call make_change to dispense bills and coins