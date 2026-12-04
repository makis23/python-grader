"""Imani's Bookstore & Café - Introductory Python shopping program."""

# Menu prices are example prices for this fictional store.
menu = {
    'A': ('Yellowface', 18.00),
    'B': ('Pride and Prejudice', 12.00),
    'C': ('The Great Gatsby', 14.00),
    'D': ('1984', 16.00),
    'E': ('Crime and Punishment', 17.00),
    'F': ('The Bluest Eye', 15.00),
    'G': ('The Count of Monte Cristo', 20.00),
    'H': ('Iced Vanilla Latte', 5.50),
    'I': ('Caramel Macchiato', 5.75),
    'J': ('Chai Latte', 5.25),
    'K': ('Hot Chocolate', 4.50),
    'L': ('Blueberry Muffin', 3.75),
    'M': ('Chocolate Croissant', 4.25),
}

# Georgia statewide sales tax is 4%; local sales taxes are not included.
# Adjust this rate if your instructor expects the combined local rate.
SALES_TAX_RATE = 0.04


def print_menu():
    """Display the menu and checkout option."""
    print('\n' + '*-' * 34)
    print("Welcome to Imani's Bookstore & Café")
    print('*-' * 34)
    print('PLEASE SELECT FROM THE FOLLOWING MENU:')
    print('\nBOOKS')
    for letter in 'ABCDEFG':
        name, price = menu[letter]
        print(f'{letter}: {name} - ${price:.2f}')
    print('\nCAFÉ')
    for letter in 'HIJKLM':
        name, price = menu[letter]
        print(f'{letter}: {name} - ${price:.2f}')
    print('N: FINISHED SHOPPING - CHECKOUT')
    print('*-' * 34)


def get_item_price(new_item):
    """Return the price of a selected item."""
    return menu[new_item][1]


def print_bag(shopping_bag):
    """Show selected products, quantities, and running subtotal."""
    print('\nHere are your items thus far:')
    print('-' * 55)
    subtotal = 0
    for letter, quantity in shopping_bag.items():
        name, price = menu[letter]
        line_total = quantity * price
        subtotal += line_total
        print(f'({quantity}) {name} @ ${price:.2f} each = ${line_total:.2f}')
    print('-' * 55)
    print(f'Subtotal: ${subtotal:.2f}')
    return subtotal


def make_change(change_due):
    """Display change in dollars and US coin denominations."""
    cents = round(change_due * 100)
    print('\nHere is your change:')
    print(f'${cents / 100:.2f}')
    if cents == 0:
        print('No change due.')
    else:
        for name, value in [('Dollars', 100), ('Quarters', 25),
                            ('Dimes', 10), ('Nickels', 5), ('Pennies', 1)]:
            count = cents // value
            cents = cents % value
            if count > 0:
                print(f'{count} {name}')
    print('\nTHANKS FOR SHOPPING WITH US!')
    print('Have a great day!')


def amount_due(total_price):
    """Display tax and total, accept sufficient payment, return change."""
    tax = round(total_price * SALES_TAX_RATE + 0.000001, 2)
    total_due = round(total_price + tax, 2)
    print(f'SUBTOTAL: ${total_price:.2f}')
    print(f'SALES TAX: ${tax:.2f}')
    print(f'TOTAL DUE: ${total_due:.2f}')
    while True:
        payment_text = input('\nEnter payment in whole dollars: ').strip()
        try:
            payment = int(payment_text)
        except ValueError:
            print('Invalid payment. Please enter a whole dollar amount.')
            continue
        if payment < 0 or str(payment) != payment_text:
            print('Invalid payment. Please enter a nonnegative whole dollar amount.')
        elif payment < total_due:
            print('Insufficient payment. Please enter enough money to cover the total.')
        else:
            return round(payment - total_due, 2)


def main():
    shopping_bag = {}
    while True:
        print_menu()
        selection = input('Selection: ').strip().upper()
        if selection == 'N':
            if not shopping_bag:
                print('Your shopping bag is empty. Please select an item first.')
                continue
            break
        if selection not in menu:
            print('Invalid selection. Please choose a letter from the menu.')
            continue
        while True:
            quantity_text = input('Enter quantity: ').strip()
            try:
                quantity = int(quantity_text)
            except ValueError:
                print('Invalid quantity. Please enter a positive whole number.')
                continue
            if quantity <= 0 or str(quantity) != quantity_text:
                print('Invalid quantity. Please enter a positive whole number.')
            else:
                break
        shopping_bag[selection] = shopping_bag.get(selection, 0) + quantity
        print(f'Added {quantity} x {menu[selection][0]} to your bag.')
        print_bag(shopping_bag)

    print('\n' + '-' * 20 + ' YOUR SHOPPING BAG ' + '-' * 20)
    subtotal = print_bag(shopping_bag)
    change = amount_due(subtotal)
    make_change(change)


if __name__ == '__main__':
    main()
