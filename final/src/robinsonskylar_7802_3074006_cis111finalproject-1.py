# --- code cell 0 ---
# create dictionary containing vending machine items
menu = {
    1: ('Silk Press', 65.00),
    2: ('Knotless Braids', 195.00),
    3: ('Quick Weave', 125.50),
    4: ('Ponytail', 58.50),
    5: ('Wash N Go', 55.90),
    6: ('Lace Front Wig', 143.70),
    7: ('Stitch Braids', 96.55),
    8: ('Blow Out', 32.50),
    9: ('Manneqin Head', 23.50)
}

# --- code cell 1 ---
# track purchases
quantities ={item: 0 for item in menu}

# print menu
def print_menu():
  print('\n========== STOP N PLOP ==========')
  for number, (name, price) in menu.items():
    print(f'{number}. {name:15} ${price:.2f}')
  print('0. Checkout')
  print('=====================================')

# --- code cell 2 ---
# get item price
def get_item_price(new_item):
  if new_item in menu:
    return menu[new_item][1]
  return 0

# --- code cell 3 ---
# make change
def make_change(change_due):
  print('\nHere is your change: ')

# convert change to cents
  cents = round(change_due * 100)

  dollars = cents // 100
  cents %= 100

  quarters = cents // 25
  cents %=25

  dimes = cents // 10
  cents %= 10

  nickels = cents // 5
  cents %= 5

  pennies = cents

  print(f'Dollars: {dollars}')
  print(f'Quarters: {quarters}')
  print(f'Dimes: {dimes}')
  print(f'Nickels: {nickels}')
  print(f'Pennies: {pennies}')

  print('\nThank you for shopping!')
  print('Have a great day!')

# --- code cell 4 ---
# Tennessee state sales tax
TAX_RATE = 0.07

# calculate amount due
def amount_due(total_price):
  subtotal = total_price
  tax = subtotal * TAX_RATE
  final_total = round(subtotal + tax, 2)

  print('\n========== CHECKOUT ==========')
  print(f'Subtotal:       ${subtotal:.2f}')
  print(f'Sales Tax:      ${tax:.2f}')
  print(f'Total Due:      ${final_total:.2f}')

  # whole dollar payment verification
  while True:
    try:
      payment = int(input('\nEnter payment in whole dollars: $'))
      if payment< final_total:
        print(f'Insufficient funds. Please enter an amount greater than or equal to {final_total}.')
      else:
        break
    except ValueError:
      print('Invalid payment. Please enter a whole dollar amount.')

  change = round(payment - final_total, 2)

  if change == 0:
    print('\nNo change due.\nThank you for shopping!\nHave a great day!')
  else:
    make_change(change)

  return change

# --- code cell 5 ---
# user item selection
def main():
  subtotal = 0.0

  print('Welcome to the Stop N Plop vending machine, where we make haircare easy!')
  print('Choose a hairstyle (or a combination of hairstyles), complete the transaction, and plop it on your head!')
  print_menu()

  while True:
    try:
      selection = int(input('\nSelect an item (or select 0 to checkout): '))
# define sentinel value
      if selection == 0:
        break
# validate user selection
      if selection not in menu:
        print('Invalid selection. Please choose an item from the menu.')
        print_menu()
        continue
# get selected item and price
      item_name = menu[selection][0]
      price = get_item_price(selection)
# update quantity and subtotal
      quantities[selection] += 1
      subtotal += price

      print(f'\nYou selected: {item_name}')
      print(f'Item price: ${price:.2f}')
      print(f'Running subtotal: ${subtotal:.2f}')
# print menu again after selection
      print_menu()

    except ValueError:
      print('Invalid input. Please enter a menu number.')
      print_menu()

# print receipt
  print('\n========== YOUR RECEIPT ==========')

  for item_number, quantity in quantities.items():
    if quantity > 0:
      name, price = menu[item_number]
      item_total = quantity * price

      print(f'{name:15} x {quantity:<3} ${item_total:.2f}')

  if subtotal == 0:
    print('\nNo items were purchased.')
    print('Have a great day!')
    return

# process checkout and payment
  amount_due(subtotal)

# start the vending machine
main()
