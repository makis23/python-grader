# Imani's Bookstore & Cafe
# Computer Science Final Project
# Prices are sample prices. Tax rate is 5% for this example.

menu = {
    'A': ('Yellowface - R. F. Kuang', 18.00),
    'B': ('Pride and Prejudice - Jane Austen', 12.00),
    'C': ('The Great Gatsby - F. Scott Fitzgerald', 14.00),
    'D': ('1984 - George Orwell', 16.00),
    'E': ('Crime and Punishment - Fyodor Dostoevsky', 17.00),
    'F': ('The Bluest Eye - Toni Morrison', 15.00),
    'G': ('The Count of Monte Cristo - Alexandre Dumas', 20.00),
    'H': ('Iced Vanilla Latte', 5.50),
    'I': ('Caramel Macchiato', 5.75),
    'J': ('Chai Latte', 5.00),
    'K': ('Hot Chocolate', 4.50),
    'L': ('Blueberry Muffin', 3.75),
    'M': ('Chocolate Croissant', 4.25)
}

TAX_RATE = 0.05
shopping_bag = {}


def print_menu():
    print('\n' + '*-' * 30)
    print("Welcome to Imani's Bookstore & Cafe!")
    print('*-' * 30)
    print('PLEASE SELECT FROM THE FOLLOWING MENU:')
    print('\nBOOKSTORE')
    for letter in 'ABCDEFG':
        name, price = menu[letter]
        print(f'{letter}: {name} - ${price:.2f}')
    print('\nCAFE')
    for letter in 'HIJKLM':
        name, price = menu[letter]
        print(f'{letter}: {name} - ${price:.2f}')
    print('\nN: FINISHED SHOPPING - CHECKOUT')
    print('*-' * 30)


def get_item_price(new_item):
    return menu[new_item][1]


def print_bag():
    print('\nHere are your items thus far:')
    print('-' * 60)
    subtotal = 0
    for letter, quantity in shopping_bag.items():
        name, price = menu[letter]
        line_total = price * quantity
        subtotal += line_total
        print(f'({quantity}) {name} @ ${price:.2f} each = ${line_total:.2f}')
    print('-' * 60)
    print(f'Running subtotal: ${subtotal:.2f}')
    return subtotal


def amount_due(total_price):
    tax = round(total_price * TAX_RATE + 0.0000001, 2)
    total = round(total_price + tax, 2)
    print('\n' + '-' * 20 + ' YOUR SHOPPING BAG ' + '-' * 20)
    for letter, quantity in shopping_bag.items():
        name, price = menu[letter]
        print(f'({quantity}) {name} @ ${price:.2f} each = ${quantity * price:.2f}')
    print('-' * 60)
    print(f'SUBTOTAL: ${total_price:.2f}')
    print(f'TAX:      ${tax:.2f}')
    print(f'TOTAL DUE: ${total:.2f}')

    while True:
        entry = input('\nPlease enter your payment in whole dollars: ').strip()
        if not entry.isdigit():
            print('Please enter a nonnegative whole-dollar amount, such as 20.')
            continue
        payment = int(entry)
        if payment < total:
            print('Insufficient payment. Please enter enough money to cover the total.')
            continue
        return round(payment - total, 2)


def make_change(change_due):
    cents = round(change_due * 100)
    print('\n' + '-' * 20 + " HERE'S YOUR CHANGE " + '-' * 20)
    if cents == 0:
        print('No change due.')
    else:
        print(f'${change_due:.2f}')
        denominations = [
            ('Dollars', 100), ('Quarters', 25), ('Dimes', 10),
            ('Nickels', 5), ('Pennies', 1)
        ]
        for name, value in denominations:
            count = cents // value
            cents = cents % value
            if count > 0:
                print(f'{count} {name}')
    print('\nTHANKS FOR SHOPPING WITH US!')
    print('Have a great day!')


# Main program
while True:
    print_menu()
    choice = input('Selection: ').strip().upper()

    if choice == 'N':
        if not shopping_bag:
            print('Your shopping bag is empty. Please select an item first.')
            continue
        break

    if choice not in menu:
        print('Invalid selection. Please choose a letter from the menu.')
        continue

    while True:
        quantity_text = input('How many would you like? ').strip()
        if quantity_text.isdigit() and int(quantity_text) > 0:
            quantity = int(quantity_text)
            break
        print('Invalid quantity. Please enter a positive whole number.')

    shopping_bag[choice] = shopping_bag.get(choice, 0) + quantity
    name = menu[choice][0]
    price = get_item_price(choice)
    print(f'Added {quantity} x {name} at ${price:.2f} each.')
    print_bag()

subtotal = sum(get_item_price(letter) * quantity
               for letter, quantity in shopping_bag.items())
change_due = amount_due(subtotal)
make_change(change_due)
