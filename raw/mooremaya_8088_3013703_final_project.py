invisibility_price = 75
mind_reading_price = 50
super_speed_price = 25
flight_price = 10
time_travel_price = 100

def menu():
    
    checkout_total = 0
    invis_amount = 0
    mr_amount = 0
    ss_amount = 0
    f_amount = 0
    tt_amount = 0
    tax_rate = 0.06
    
    
    def shopping_bag():
        print("-"*20, "YOUR SHOPPING BAG", "-"*20)
        if invis_amount > 0:
            print(f"\n({invis_amount}) @ ${invisibility_price} per day")
            #print("-"*59)
        else:
            pass
        if mr_amount > 0:
            print(f"\n({mr_amount}) @ ${mind_reading_price} per day")
            #print("-"*59)
        else:
            pass 
        if ss_amount > 0:
            print(f"\n({ss_amount}) @ ${super_speed_price} per day")
            #print("-"*59)
        else:
            pass
        if f_amount > 0:
            print(f"\n({f_amount}) @ ${flight_price} per day")
            #print("-"*59)
        else:
            pass
        if tt_amount > 0:
            print(f"\n({tt_amount}) @ ${time_travel_price} per day")
            #print("-"*59)
        else:
            pass
        print("-"*59)
        
    def amount_due():
        print(f"SUBTOTAL: ${checkout_total:.2f}")
        print(f"TAX: ${tax:.2f}")
        print(f"\nTOTAL DUE: ${total_due:.2f}")
        
        while True:
            payment = int(input("Please enter your payment in whole dollars: "))
            if payment == total_due:
                print("Payment accepted. Thank you for shopping with us!")
                break
            elif payment > total_due:
                change = payment - total_due
                print(f"Your change is ${change:.2f}! Thank you for shopping with us!")
                break
            else:
                new_total = total_due - payment
                print(f"Your new total is ${new_total:.2f}")
                continue
    
    print("*_"*20, "\nWelcome to the Superpower Vending Machine!", "\n"+"*_"*20) # Title design
    
    print("A) Invisibility         ${:.2f}".format(invisibility_price))
    print("B) Mind Reading         ${:.2f}".format(mind_reading_price))
    print("C) Super Speed          ${:.2f}".format(super_speed_price))
    print("D) Flight               ${:.2f}".format(flight_price))
    print("E) Time Travel         ${:.2f}".format(time_travel_price))
    print("F) CHECKOUT")
    
    print("*_"*20)
    
    selection = input("Selection: ").upper()
    
    while selection != "F":
        selection = input("Selection: ").upper()
        if selection == "A":
            checkout_total += invisibility_price
            tax = tax_rate*checkout_total
            total_due = checkout_total + tax
            invis_amount += 1
            shopping_bag()
        elif selection == "B":
            checkout_total += mind_reading_price
            tax = tax_rate*checkout_total
            total_due = checkout_total + tax
            mr_amount += 1
            shopping_bag()
        elif selection == "C":
            checkout_total += super_speed_price
            tax = tax_rate*checkout_total
            total_due = checkout_total + tax
            ss_amount += 1
            shopping_bag()
        elif selection == "D":
            checkout_total += flight_price
            tax = tax_rate*checkout_total
            total_due = checkout_total + tax
            f_amount += 1
            shopping_bag()
        elif selection == "E":
            checkout_total += time_travel_price
            tax = tax_rate*checkout_total
            total_due = checkout_total + tax
            tt_amount += 1
            shopping_bag()
        elif selection == "F":
            amount_due()
        else:
            print("Please make a valid selection")
    
menu()