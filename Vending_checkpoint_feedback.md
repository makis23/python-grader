# Vending-machine checkpoint

23 programs. Scored on the 75-point code rubric from the screenshot. Comments are written to paste into Canvas.

The 25-point algorithm worksheet was not in the zip, so it is not scored. Extra-credit functions are noted and are not added to the 75. Nia Scott's file is marked late, and no late penalty is in the score. About 9 of the roughly 32 students are not in `submissions.zip`.

The spreadsheet `Vending_checkpoint_grades.xlsx` is the gradebook. Totals there are formulas. This file is the same comments, in reading order.

## For you, before you send it

- Amaya Anderson's file does not compile. Her 38 is partial credit for code that is written and cannot be run. The comment lists the six fixes.
- Ashleigh Byles' uploaded file does not start, because the last line is `main()\`. Her 72 is the score once that backslash is deleted. The comment says to treat it as 0 if you only grade a file that runs.
- Gabrielle Rowe's last line says ChatGPT helped write portions of the code. The score was not changed for that.
- Files that run were given a bad menu choice, a repeated item, a short payment, and a payment that makes change. The coin count was checked against that change.

## Roster

| Student | Score | Runs | Late |
|---|---:|---|---|
| Raymonet Adeyemi | 75 / 75 | Yes | No |
| Amaya Anderson | 38 / 75 | No | No |
| Chelsey Blanton | 75 / 75 | Yes | No |
| Ashleigh Byles | 72 / 75 | No | No |
| Saraina Christopher | 58 / 75 | Yes | No |
| Nia Givens | 75 / 75 | Yes | No |
| Gabrielle Glass | 75 / 75 | Yes | No |
| Kaia Hall | 75 / 75 | Yes | No |
| Egypt Haricha | 75 / 75 | Yes | No |
| Kelsey Harpe | 72 / 75 | Yes | No |
| Tori Jarrett | 72 / 75 | Yes | No |
| Mikayla Jones | 75 / 75 | Yes | No |
| Zaleigha Kelley | 72 / 75 | Yes | No |
| Kristin Martin | 75 / 75 | Yes | No |
| Tedesia McGuffie | 75 / 75 | Yes | No |
| Alexandra Mereu | 75 / 75 | Yes | No |
| Maya Moore | 44 / 75 | Yes | No |
| Milaya Phillip | 71 / 75 | Yes | No |
| Makaila Pierson | 75 / 75 | Yes | No |
| Gabrielle Rowe | 72 / 75 | Yes | No |
| Nia Scott | 75 / 75 | Yes | Yes |
| Cara Virgo | 75 / 75 | Yes | No |
| Imani Watson | 75 / 75 | Yes | No |

Class total of the 23 scores: 1621. Average: 70.5.

Full credit: Raymonet Adeyemi, Chelsey Blanton, Nia Givens, Gabrielle Glass, Kaia Hall, Egypt Haricha, Mikayla Jones, Kristin Martin, Tedesia McGuffie, Alexandra Mereu, Makaila Pierson, Nia Scott, Cara Virgo, Imani Watson.

## Raymonet Adeyemi — 75 / 75

**For the Culture — TV-pass vending.** File: `adeyemiraymonet_15908_3014534_RA_Final Project Deliverable #2.py`. Runs as submitted: Yes. Late: No.

75/75. For the Culture is a complete vending machine. The menu has six shows, checkout is G, the bag shows quantities, tax is 6%, payment is whole dollars, and change is broken into bills and coins.

Checked: two Abbott Elementary passes were $50.00, tax $3.00, total $53.00. Paying $53 printed "No change due." Two Martin passes were $30.00, tax $1.80, total $31.80. A $20 payment was refused, and $40 came back as 8 dollars and 2 dimes. A bad letter was rejected.

Before the final: rename item_price to get_item_price if extra credit requires that exact name. The checkout line says "Finishing Shopping."

Extra credit, not in the 75: Partial — get_item_price is named item_price.

## Amaya Anderson — 38 / 75

**Boogie & Groove Vinyl Vault.** File: `andersonamaya_8106_3014085_CIS Project 2.py`. Runs as submitted: No. Late: No.

38/75. This file does not run. Python stops with an IndentationError around the payment loop, before any menu appears. The vinyl shop is in the file: five records, checkout on 6, a cart, 8% tax, a short-payment message, "No change due.", and coin math. Those rows are partial because the behavior is written and cannot be demonstrated.

Fix this first, in this order:
1. Indent the body of amount_due so it belongs to the function. Right now the tax math sits at the top level and runs on import.
2. Indent the coin counting so it is inside make_change. It currently runs at import and looks for change_due before the function is ever called.
3. In print_menu, item[artist] must be item["artist"].
4. chocice should be choice, and cart_quantites should be cart_quantities.
5. if name == "_main_" should be if __name__ == "__main__".
6. The checkout block is nested inside the cart for-loop. Move choice 6 and choice 7 out so they sit beside the item selection, not inside it.

After it starts, run one purchase all the way to coins and compare it with the sample. The theme and the four extra-credit function names are already there.

Extra credit, not in the 75: Named, but the file does not run.

## Chelsey Blanton — 75 / 75

**Makeup vending machine.** File: `blantonchelsey_7891_3014542_Deliverable_2.ipynb`. Runs as submitted: Yes. Late: No.

75/75. The makeup machine is complete, and prices are stored in cents, which keeps the coin count exact.

Checked: two lipsticks were $37.00, tax $3.29, total $40.29. A $10 payment was refused. $50 came back as 9 dollars, 2 quarters, 2 dimes, and 1 penny. A bad letter was rejected and the menu came back. Checkout with an empty cart prints "Nothing selected." and exits.

This is ready for the November 22 final. All four extra-credit functions are present.

Extra credit, not in the 75: Yes — all four functions.

## Ashleigh Byles — 72 / 75

**Campus Medical & RX Pharmacy.** File: `bylesashleigh_7578_3014611_deliverable_number_2.py`. Runs as submitted: No. Late: No.

72/75 for the program. The file you uploaded does not run. The last line is main()\ and that backslash is a syntax error, so Python never starts the pharmacy. Delete the backslash.

With that character removed, the rest checked out. Two Ibuprofen (A1) were $6.50, Georgia tax $0.26, total $6.76. A $1 payment was refused with the amount still owed. $20 came back as 13 dollars, 2 dimes, and 4 pennies. A bad code was rejected. The receipt shows the quantity. "No change due." is in make_change for an exact payment.

The 3-point gap is the running subtotal. After each pick you print the item you just chose, and the receipt at the end is right, but the shopper never sees an updated cart total while they are still selecting. Print a Total line after every selection.

If this checkpoint only awards points to a file that runs, the uploaded file is a 0 until that backslash is gone. The 72 above is the score of the program once it starts.

Extra credit, not in the 75: Yes — file does not start until the last character is deleted.

## Saraina Christopher — 58 / 75

**Blush & Flow Boutique.** File: `christophersaraina_11590_3011506_blush_and_flow_boutique_saraina_christopher_final_project_deliverable_2.py`. Runs as submitted: Yes. Late: No.

58/75. Blush & Flow completes the menu, the cart, the tax, and the payment. It does not dispense coins.

Checked: the menu prints at the start and after each pick, with five items and checkout on F. Two Regular Pads were $4.50, tax $0.18, total $4.68. The bag showed (2) and the running total. A bad letter was rejected. A $1 payment was rejected, and $10 produced "Change due: $5.32".

Before the final, add the change breakdown from the sample. Convert the change to cents and print how many dollars, quarters, dimes, nickels, and pennies that is. $5.32 is 5 dollars, 1 quarter, 1 nickel, and 2 pennies. When the payment equals the total, print "No change due." The current line "Change due: $0.00" is a different sentence, so that row is partial.

The four extra-credit functions are not in this file. Each one is 5 points on the final, separate from this 75. print_menu, get_item_price, amount_due, and make_change match the pieces you already have. Move them into functions.

Extra credit, not in the 75: No.

## Nia Givens — 75 / 75

**The Swedish Candy Shop.** File: `givensnia_7986_3014536_Vending_Machine_Project.ipynb`. Runs as submitted: Yes. Late: No.

75/75. The Swedish Candy Shop follows the sample layout and the purchase checked out.

Checked: two Swedish Fish were $6.00, tax $0.24, total $6.24. A $1 payment was refused and the message said $5.24 was still owed. $20 came back as 13 dollars, 3 quarters, and 1 penny. A bad letter was rejected. Checkout with an empty cart stays on the menu.

This is ready for the final. All four extra-credit functions are present.

Extra credit, not in the 75: Yes — all four functions.

## Gabrielle Glass — 75 / 75

**The Glow Station.** File: `glassgabrielle_7559_3014400_project_2_glass.py`. Runs as submitted: Yes. Late: No.

75/75. The Glow Station completes every rubric row, and the customer can enter a quantity instead of pressing the item once per unit.

Checked: three deodorants were $9.00, Atlanta tax $0.63, total $9.63. A short payment was refused and had to be entered again in full. $20 came back as 10 dollar bills, 1 quarter, 1 dime, and 2 pennies. Item 9 was rejected. Prices are stored in cents.

Before the final: the menu says "Toothpase." Extra credit asked amount_due to collect the payment and return the change. Yours prints the total, and get_payment takes the money. Fold the payment loop into amount_due if you want that function's 5 points.

Extra credit, not in the 75: Partial — payment is collected in get_payment, not inside amount_due.

## Kaia Hall — 75 / 75

**Kaia's Koncessions.** File: `hallkaia_7092_3013904_Kaia_Hall_Final_Project_Deliverable_2.ipynb`. Runs as submitted: Yes. Late: No.

75/75. A real order runs correctly, including tax and coins.

Checked: three Twisted Elix'r were $9.00, tax $0.80, total $9.80. A $1 payment was refused. $10 came back as 2 dimes, with the other denominations printed as zero. A letter instead of an item number was rejected. "No change due." is printed when the change is zero.

Fix this before the final demo. Checkout with an empty cart still calls make_change(change), and change was never set, so the program stops with NameError: name 'change' is not defined. Call make_change only in the branch that took a payment. The banner spells the shop "Konsessions" in one place and "Koncessions" in another.

Extra credit, not in the 75: Yes — all four functions.

## Egypt Haricha — 75 / 75

**Juicy Joy.** File: `harichaegypt_11900_3014527_Egypt_H deliv2.py`. Runs as submitted: Yes. Late: No.

75/75. Juicy Joy is complete.

Checked: two Glow Getters were $11.00, tax $0.98, total $11.98. The cart showed the quantity and a running subtotal, and the menu printed again. A bad letter was rejected. A short payment was refused. $20 came back as 8 dollars and 2 pennies. "No change due." is printed when the change in cents is zero.

This is ready for the final. All four extra-credit functions are present.

Extra credit, not in the 75: Yes — all four functions.

## Kelsey Harpe — 72 / 75

**Harpe House Fragrances — custom perfume.** File: `harpekelsey_7938_3009596_Project_2_Deliverable_2_(Harpe_House) (1).ipynb`. Runs as submitted: Yes. Late: No.

72/75. Harpe House is a custom perfume blend rather than a row of fixed products, and the payment path works.

Checked: a 0.5 oz vanilla in a travel bottle was $9.00, tax $0.36, total $9.36. $5 was refused. $20 came back as 10 dollars, 2 quarters, 1 dime, and 4 pennies. Bad bottle numbers, a sixth fragrance, and a blend that does not fill the bottle are all rejected. "No change due." is printed when change is zero. The receipt shows each note in ounces, which is the quantity for this theme. Five fragrances are on the menu, and 6 is the checkout sentinel.

The 3 points off are the running subtotal. The dollar total appears on the order screen after the blend is finished. While the customer is still choosing notes, print a running dollar subtotal. The two time.sleep calls pause the program for about five seconds during a demo. You can leave them, but expect the wait.

Extra credit, not in the 75: Yes — all four functions.

## Tori Jarrett — 72 / 75

**The Beauty Bar.** File: `jarretttori_8514_3012391_tori_jarrett_beauty_bar_final.py`. Runs as submitted: Yes. Late: No.

72/75. The Beauty Bar has the cleanest money handling in the set. Tax uses Decimal, and each whole-dollar deposit is added to what was already inserted.

Checked: two lip glosses showed "Lip Gloss x 2 = $10.00" on the cart. Tax was $0.89, total $10.89. Inserting $1 printed the $9.89 still owed. Inserting $20 more counted as $21 paid and came back as one $10 bill, one dime, and one penny. A bad entry was rejected. "No change due." is printed when the change is zero.

The 3 points off are the running subtotal of the whole cart. Each line shows its own total. With two different products, the shopper has to add the lines. Put one Total under the cart before checkout. That is the only gap.

Extra credit, not in the 75: Yes — all four functions.

## Mikayla Jones — 75 / 75

**The Love We Give — romance bookstore.** File: `jonesmikayla_7590_3014030_Project_2_Deliverable_2.ipynb`. Runs as submitted: Yes. Late: No.

75/75. The Love We Give bookstore is complete.

Checked: two copies of Seven Days in June were $30.00, tax $1.20, total $31.20. The current subtotal and the quantity printed after each book. Book 9 was rejected. A $1 payment was refused. $40 came back as 8 dollar bills, 3 quarters, and 1 nickel. An empty checkout says no books were purchased and does not ask for money.

This is ready for the final. All four extra-credit functions are present.

Extra credit, not in the 75: Yes — all four functions.

## Zaleigha Kelley — 72 / 75

**Pocket Perfumes.** File: `kelleyzaleigha_15774_3013829_PocketPerfumesVending.ipynb`. Runs as submitted: Yes. Late: No.

72/75. Pocket Perfumes calculates tax and change correctly.

Checked: two Vanillas were $24.00, tax $0.96, total $24.96. After each pick the program printed the perfume and "Quantity selected: 2", then the menu again. A bad number was rejected. A short payment was refused. $40 came back as one $10 bill, one $5 bill, and 4 pennies. The receipt says "Vanilla x 2".

The 3 points off are the running subtotal. The shopper does not see the other items in the bag, or a dollar total, until checkout. After each selection, print the whole cart and a Total line, the way the sample does. Put the price on the receipt line as well.

Extra credit, not in the 75: Yes — all four functions.

## Kristin Martin — 75 / 75

**Study Break Vending.** File: `martinkristin_11484_3014016_vending_machine_project.py`. Runs as submitted: Yes. Late: No.

75/75. Study Break Vending completes a normal purchase.

Checked: two Hot Chips were $4.50, tax $0.18, total $4.68. The cart listed the quantity and a running subtotal. A bad letter was rejected and the menu reprinted. A $1 payment was refused. $10 came back as 5 dollars, 1 quarter, 1 nickel, and 2 pennies. "No change due." is printed when change is zero.

Fix this before the final, even though it was not deducted here. Payment is int(input(...)) with no check. Typing a letter or 10.50 stops the program with ValueError. Reject that input and ask again, the same way a bad menu letter is rejected. A normal whole-dollar payment already works, which is why this row stayed full.

Extra credit, not in the 75: Yes — all four functions.

## Tedesia McGuffie — 75 / 75

**Bundles & Pout.** File: `mcguffietedesia_7097_3013823_project 2 alg. 2.py`. Runs as submitted: Yes. Late: No.

75/75. Bundles & Pout completes a normal purchase, including a larger total.

Checked: two 16-inch body-wave bundles were $130.00, tax $5.20, total $135.20. The cart showed quantity and a running subtotal. A bad code was rejected. $10 was refused. $200 came back as 64 dollars, 3 quarters, and 1 nickel. "No change due." is printed when change is zero. The receipt is printed after the coins.

Same fix as a few classmates, and it was not deducted because a whole-dollar payment works. int(input(...)) on the payment line crashes if the customer types a letter or cents. Catch that and ask again before the final demo.

Extra credit, not in the 75: Yes — all four functions.

## Alexandra Mereu — 75 / 75

**Alex's Crave Cave.** File: `mereusalexandra_8517_3014571_Alex's_Crave_Cave.ipynb`. Runs as submitted: Yes. Late: No.

75/75. Alex's Crave Cave is complete, and the payment behaves like a vending machine: each deposit is added, and C cancels and refunds what was already inserted.

Checked: two Cool Ranch Doritos were $3.00, tax $0.12, total $3.12. The cart and the running subtotal updated, and the menu reprinted. A bad letter was rejected. Inserting $1 printed the $2.12 still owed. Inserting $10 more counted as $11 paid and came back as 7 dollars, 3 quarters, 1 dime, and 3 pennies.

This is ready for the final. All four extra-credit functions are present.

Extra credit, not in the 75: Yes — all four functions.

## Maya Moore — 44 / 75

**Superpower Vending Machine.** File: `mooremaya_8088_3013703_final_project.py`. Runs as submitted: Yes. Late: No.

44/75. The superpower menu, the five prices, checkout on F, and 6% tax are in place. The selection loop, the receipt, and the change are not.

Checked, and these are the defects:
1. The first selection is thrown away. The program reads a selection, then the loop immediately reads another one before it looks at the first. Entering A, then D, then F bought only Flight at $10. The invisibility choice never reached the bag. Read the next selection at the bottom of the loop, after the current one has been processed.
2. The bag prints "(1) @ $75 per day" with no power name. Put the name on that line and on the receipt. That is why the item line and the quantity line are partial.
3. There is no coin breakdown. Change is one number, "Your change is $0.50." Print dollars, quarters, dimes, nickels, and pennies. $0.50 is 2 quarters.
4. Exact payment prints "Payment accepted" rather than "No change due."
5. A short payment prints "Your new total is $59.50" and then ignores the money. On a $79.50 total, $20 followed by $80 returned $0.50 in change, so the $20 was not kept and the total was still $79.50. Either subtract the deposit from the amount owed, or tell the customer to enter the full amount again. Do not call the remainder a new total unless the next payment is compared with that remainder.
6. Checkout crashes if F is chosen before any counted item, because tax was never set (NameError). A letter at the payment prompt also crashes, because payment uses int() with no check.

The running subtotal is updated in a variable and only printed at checkout. Print it on the bag after each power. The four extra-credit functions are not set up as the assignment named them.

Extra credit, not in the 75: No.

## Milaya Phillip — 71 / 75

**2nd Generation mocktail shop.** File: `phillipmilaya_3919_3009586_comp_sci_project.py`. Runs as submitted: Yes. Late: No.

71/75. 2nd Generation completes the menu, the cart, the tax, and the coins. The missing row is the exact sentence for a zero change.

Checked: two Sorrel Sunsets were $17.00, tax $0.68, total $17.68. The cart showed the quantity and a current subtotal. Drink 9 was rejected. $1 was refused. $20 came back as 2 dollars, 1 quarter, 1 nickel, and 2 pennies. Checkout is the word "checkout" on the menu, and an empty cart will not check out.

When the payment matches the total, the program prints Dollars: 0, Quarters: 0, and the rest of the zeros. It never prints "No change due." Add that sentence when change is zero, and skip the zero coin lines. That is the only deducted row. All four extra-credit functions are present.

Extra credit, not in the 75: Yes — all four functions.

## Makaila Pierson — 75 / 75

**Box of Beauty.** File: `piersonmakaila_11420_3013541_deliverable2.ipynb`. Runs as submitted: Yes. Late: No.

75/75. Box of Beauty is complete.

Checked: two lip glosses were $10.00, tax $0.89, total $10.89. The cart showed the quantity and a running subtotal. A bad letter was rejected. A $1 payment was refused. $20 came back as 9 dollars, 1 dime, and 1 penny. "No change due." is printed when the change is zero. An empty cart exits without asking for money.

Optional polish: after "No change due.", make_change still prints a zero for every coin. You can skip those lines. Otherwise this is ready for the final.

Extra credit, not in the 75: Yes — all four functions.

## Gabrielle Rowe — 72 / 75

**Build-A-Bae.** File: `rowegabrielle_7765_3014393_gabriellerowe_2.py`. Runs as submitted: Yes. Late: No.

72/75. Build-A-Bae completes the purchase, the tax, and the coins.

Checked: the 5'0–5'5 height trait was $3.00, tax $0.27, total $3.27. The cart showed "5'0-5'5 Height x 1" and a subtotal. A bad category was rejected. A short payment was refused. $10 came back as 6 dollars, 2 quarters, 2 dimes, and 3 pennies. "No change due." is in the code for an exact payment. There are more than five traits.

The 3 points off are the menu at the start. The first screen lists Height, Personality, Appearance, Relationship Traits, and Lifestyle, with no prices. The traits and prices appear only after a category is chosen. Print the items and their prices on the opening menu. Checkout on F can stay where it is.

The last line of the file says ChatGPT was used to help develop, organize, and write portions of the code. There are no extra-credit functions in this file.

Extra credit, not in the 75: No. Last line discloses ChatGPT helped write portions of the code..

## Nia Scott — 75 / 75

**Pretty Girl Essentials.** File: `scottnia_LATE_8523_3014765_Untitled13 (1).ipynb`. Runs as submitted: Yes. Late: Yes.

75/75. Pretty Girl Essentials is complete. The uploaded filename is marked LATE. This score does not include a late penalty. That decision stays with the instructor.

Checked: two lip glosses were $10.00, tax $0.89, total $10.89. The cart showed the quantity and a running subtotal. A bad letter was rejected. $1 was applied and the program said $9.89 was still owed. Another $20 brought the payment to $21 and came back as 10 dollars, 1 dime, and 1 penny. An empty checkout exits cleanly. "No change due." is printed when change is zero.

The program itself is ready for the final.

Extra credit, not in the 75: Yes — all four functions.

## Cara Virgo — 75 / 75

**Immunity Boost Station.** File: `virgocara_8535_3014573_project_2_deliverable_2.py`. Runs as submitted: Yes. Late: No.

75/75. Immunity Boost Station is complete.

Checked: two Elderberry Gummies were $16.00, tax $1.42, total $17.42. The cart and the subtotal updated after each item. A bad letter was rejected. $1 was kept and the remaining balance printed. Another $20 brought the payment to $21 and came back as 3 dollars, 2 quarters, 1 nickel, and 3 pennies. An empty checkout exits without asking for money. "No change due." is printed when the change in cents is zero.

This is ready for the final. All four extra-credit functions are present.

Extra credit, not in the 75: Yes — all four functions.

## Imani Watson — 75 / 75

**Imani's Bookstore & Cafe.** File: `watsonimani_12174_3014036_imani'sBookstore.py`. Runs as submitted: Yes. Late: No.

75/75. Imani's Bookstore & Cafe is complete, with 13 items across books and the cafe.

Checked: two copies of Yellowface were $36.00, tax $1.80 (5%), total $37.80. The program asks how many, rejects a bad quantity, and prints the bag with a running subtotal. A bad letter was rejected. A $10 payment was refused. $50 came back as 12 dollars and 2 dimes. An empty checkout stays on the menu. "No change due." is printed when the change in cents is zero.

This is ready for the final. All four extra-credit functions are present.

Extra credit, not in the 75: Yes — all four functions.
