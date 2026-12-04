# Boogie & Groove Vinyl Vault - R&B Vinyl Vending Machine
# Location Context: Georgia (Using an 8% combined state & local sales tax rate)

# Global Inventory with set prices and item details
inventory = {
    1:{"title": "Hypnos", "artist": "Ravyn Lenae", "price": 24.99},
    2:{"title": "A Seat at the Table", "artist": "Solange", "price": 29.99},
    3:{"title": "Ctrl", "artist": "SZA", "price": 21.99},
    4:{"title": "New Avatar", "artist": "Kelela", "price": 26.50},
    5:{"title": "It Was Good Until It Wasn't", "artist": "Kehlani", "price": 22.50}
}

# Extra Credit Function 1: non-value returning function to print out the menu
def print_menu():
    """Prints the vending machine item catalog and options."""
    print("\n" + "=" * 55)
    print("    🎶 WELCOME TO THE GROOVE & GROOVE VINYL VAULT 🎶")
    print("=" * 55)
    print("Selectan R&B vinyl record to add to your crate:")
    for key, item in inventory.items():
        print(f"[{key}] {item['title]} by {item[artist']}- ${item['price']:.2f}")
    print("[6] Checkout & Finish Shopping")
    print("[7] Cancel / Exit Program")
    print("-" * 55)
    
# Extra Credit Function 2: A value returning function that returns an item’s price
def get_item_price(item_key):
    """Returns the price of a selected item based on its menu key."""
    if item_key in inventory:
        return inventory[item_key]['price']
    return 0.00

# Extra Credit Function 3:Calculate the user's change in dollars and coins and print closing message
def make_change(change_due):
    """Calculates and breaks down change into dollar bills, quarters, dimes, nickels, and pennies."""
    if change_due == 0:
        print("\nExact payment recieved. No change due.")
    else:
        print(f"\nHere is your change: ${change_due:.2f}")

# Convert total change to cents to avoid floating-point rounding errors
total_cents = round(change_due * 100)

dollars = total_cents // 100
total_cents %= 100

quarters = total_cents // 25
total_cents %= 25

dimes = total_cents // 10
total_cents %= 10

nickels = total_cents // 5
total_cents %= 5

pennies = total_cents

print("---Change Breakdown ---")
if dollars > 0:
    print(f" Dollar Bills ($1): {dollars}")
if quarters > 0:
    print(f" Quarters ($0.25): {quarters}")
if dimes > 0:
    print(f" Dimes ($0.10): {dimes}")
if nickels > 0:
    print(f" Nickels ($0.05): {nickels}")
if pennies > 0:
    print(f" Pennied ($0.01): {pennies}")
    
print("\nHave a great day and keep the music playing!🎶")

# EXTRA CREDIT FUNCTION 4: prints subtotal and final total with sales tax, requests whole dollar payment, returns change due
def amount_due(subtotal):
    """Calculates state tax, displays total due, takes whole dollar payment, and returns change due."""
tax_rate = 0.08  # 8.0% 
tax_amount = subtotal * tax_rate
grand_total = subtotal + tax_amount

print("\n" + "=" * 45)
print("    Checkout Summary")
print("=" * 45)
print(f"Subtotal:    ${subtotal:>6.2f}")
print(f"Sales Tax:    ${tax_amount:>6.2f}")
print(f"Final Amount Due:    ${grand_total:>6.2f}")
print("=" * 45)

# Accept payment in whole dollars with validation
while True:
         try:
            payment = int(input("Enter whole dollar amount for payment ($): "))
            if payment < grand_total:
                print(f"Insufficient funds! You provided ${payment}.00, but you still owe at least ${grand_total:.2f}. Please enter sufficient funds.")
            else:
                change_due = payment - grand_total
                return change_due, payment, grand_total, tax_amount
        except ValueError:
            print("Invalid input! Please enter a valid whole dollar amount (e.g., 30, 45, 50).")

            
# Main Program Execution Loop
def run_vending_machine():
    # Shopping cart data structure using a dictionary to track quantities {item_key: quantity}
    cart_quantities = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
    
    while True:
        print_menu()
        
        # Handling invalid options
        user_input = input("Enter your selection (1-7): ")
        
        try:
            chocice = int(user_input)
        except ValueError:
            print("\nInvalid input. Please enter a valid menu number (1-7).")
            continue
            
        if choice in inventory:
            selected_item = inventory[choice]
            cart_quantites[choice] += 1
            item_price = get_item_price(choice)
            
            print(f"\nSelected item: {selected_item['title']} by {selected_item['artist']} (${item_price:.2f})")
            
            # Display updated shopping cart status
            print("---Current Crate Contents---")
            item_count = 0
            for k, qty in cart_quantities.items():
                if qty > 0:
                    print(f" {inventory[k]['title']} x {qty} (${inventory[k]['price'] * qty:.2f})")
                    item_count += qty
                    print(f"Total items in crate: {item_count}\n")
                elif choice == 6:
                    # Check if cart is empty before checking out
                    total_items = sum(cart_quantities.values())
                    if total_items == 0:
                        print("\nYour crate is empty! Please select at least one vinyl before checking out.")
                        continue
                  
                     # Calculate subtotal based on quantities
                    subtotal = sum(cart_quantities[k] * inventory[k]['price'] for k in cart_quantities)
                    
                    # Call amount_due function to process payment
                    change_due, payment, grand_total, tax_amount = amount_due(subtotal)
                    
                    # Print Formal Official Receipt
                    print("\n" + "=" * 50)
                    print("    BOOGIE & GROOVE VINYL VAULT - RECEIPT")
                    print("=" * 50)
                    for k, qty in cart_quantities.items():
                        if qty > 0:
                            item_name = inventory[k]['title']
                            item_total = qty * inventory[k]['price']
                            print(f" {qty}x {item_name:<26} ${item_total:>6.2f}")
                    print("-" * 50)
                    print(f"Subtotal:    ${subtotal:>6.2f}")
                    print(f"Sales Tax:    ${tax_amount:>6.2f}")
                    print(f"Final Amount Due:    ${grand_total:>6.2f}")
                    print(f"Payment:    ${payment:>6.2f}.00")
                    print(f"Change Due:    ${change_due:>6.2f}")
                    print("=" * 50)   
                    
                    # Call make_change function
                    make_change(change_due)
                    break
                 
                elif choice == 7:
                    print("\nExiting Boogie & Groove Vinyl Vault. Thank you for visiting!")
                    break   
            else:
                 print("\nError: Invalid menu number. Please select an option between 1 and 7.")
                      
if name == "_main_":
   run_vending_machine()
                  
                    

            
                
                        
                        
                   
            
        

