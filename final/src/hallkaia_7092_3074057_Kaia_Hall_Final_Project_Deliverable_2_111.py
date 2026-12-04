# --- code cell 0 ---
sales_tax_rate = 0.089
menu = {
    1: ("Twisted Elix'r Bubbl'r", 3.00),
    2: ("Crispy Chicken Caesar Salad", 6.00),
    3: ("Chick-fil-A Chicken Biscuit", 5.00),
    4: ("Soft Pretzel", 3.50),
    5: ("Apple, Cheese & Pretzel Snack Box", 5.50)
}

cart = {}

def print_menu():
  print("\n=============== Kaia's Koncessions ===================")
  print("Grab Kaia's favorite foods and drinks here. We know you'll love them!")
  print("==================================")

  for number, item in menu.items():
    print(f"{number}. {item[0]} - ${item[1]:.2f}")

  print ("0. Checkout")
  print("==================================")

def get_item_price(new_item):
  return menu[new_item][1]

def display_cart():
  print("\n Your Shopping Cart")
  print("-----------------------------------")

  subtotal = 0

  for item_number, quantity in cart.items():
    name = menu[item_number][0]
    price = get_item_price(item_number)
    item_total = price * quantity

    print(f"{name} x {quantity} = ${item_total:.2f}")

    subtotal += item_total

  print("-----------------------------------")
  print(f"Running Subtotal: ${subtotal:.2f}")

def amount_due(total_price):

  subtotal = round(total_price, 2)
  tax = round(subtotal * sales_tax_rate, 2)
  total = round(subtotal + tax, 2)

  print("\n=============== CHECKOUT ===================")
  print(f"Subtotal: ${subtotal:.2f}")
  print(f"Sales Tax: ${tax:.2f}")
  print(f"Total Due: ${total:.2f}")

  total_cents = round(total * 100)

  while True:
    try:
      payment = int(input("\nEnter payment in whole dollars:"))

      if payment <= 0:
        print("Please enter a positive payment amount.")
        continue

      payment_cents = payment * 100

      if payment_cents < total_cents:
        print("Insufficient payment. Please enter more money.")
      else:
        change_cents = payment_cents - total_cents
        return change_cents / 100

    except ValueError:
      print("Invalid entry. Please enter whole dollars only.")

def make_change(change_due):
  change_cents = round(change_due * 100)
  print("\n================ CHANGE ==================")
  print(f"Here is your change: ${change_due:.2f}")

  dollars = change_cents // 100
  change_cents = change_cents % 100

  quarters = change_cents // 25
  change_cents = change_cents % 25

  dimes = change_cents // 10
  change_cents = change_cents % 10

  nickels = change_cents // 5
  change_cents = change_cents % 5

  pennies = change_cents

  print(f"Dollars: {dollars}")
  print(f"Quarters: {quarters}")
  print(f"Dimes: {dimes}")
  print(f"Nickels: {nickels}")
  print(f"Pennies: {pennies}")

  if change_due == 0:
    print("No change due.")

print("Welcome to Kaia's Koncessions!")

while True:
  print_menu()

  try:
    selection = int(input("Please select an item (0 to checkout):"))

  except ValueError:
    print("Invalid input. Please enter a menu number.")
    continue

  if selection == 0:
    break

  if selection not in menu:
    print("Invalid selection. Please choose an item from the menu.")
    continue

  selected_name = menu[selection][0]
  selected_price = get_item_price(selection)

  print(f"\nYou selected: {selected_name}")
  print(f"Price: ${selected_price:.2f}")

  try:
    quantity = int(input("How many would you like?"))

    if quantity <= 0:
      print("Please enter a quantity greater than zero.")
      continue

  except ValueError:
    print("Please enter a valid whole number.")
    continue

  if selection in cart:
    cart[selection] += quantity
  else:
    cart[selection] = quantity

  print (f"Added {quantity} {selected_name}(s) to your cart.")

  display_cart()

if len(cart) == 0:
  print("Your cart is empty. No purchase was made.")

else:
  subtotal = 0

  for item_number, quantity in cart.items():
    subtotal += get_item_price(item_number) * quantity

  change = amount_due(subtotal)

  print("\n================ YOUR RECEIPT ==================")

  for item_number, quantity in cart.items():
    name = menu[item_number][0]
    price = get_item_price(item_number)
    item_total = price * quantity

    print(f"{name} x {quantity}: ${item_total:.2f}")

  tax = round(subtotal * sales_tax_rate, 2)
  total = round(subtotal + tax, 2)
  payment = total + change

  print("-----------------------------------")
  print(f"Subtotal: ${subtotal:.2f}")
  print(f"Sales Tax: ${tax:.2f}")
  print(f"Total Due: ${total:.2f}")
  print(f"Total Paid: ${payment:.2f}")
  print(f"Change Returned: ${change:.2f}")

  make_change(change)

  print("\nThank you for shopping at Kaia's Koncessions!")
  print("Have a great day!")

