# -*- coding: utf-8 -*-
"""Build the 75-point gradebook and the Canvas feedback packet."""
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.chart.shapes import GraphicalProperties
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.chart.legend import Legend
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.worksheet.datavalidation import DataValidation
from pathlib import Path

OUT = Path(r"C:\Users\User\Documents\python-grader")

# Awarded points, in rubric order. Only full, partial, or 0 from the screenshot.
# menu, custom, five, sentinel, print_item, qty,
# subtotal, checkout, valid, tax, whole, change,
# insuff, nochange, coins, denoms
MAX = (5, 3, 3, 5, 4, 5, 5, 3, 5, 5, 4, 3, 6, 4, 8, 7)
PARTIAL = (2, 1, 1, 2, 2, 2, 2, 1, 2, 2, 2, 1, 3, 2, 4, 3)
LABELS = [
    "Menu at start",
    "Custom items",
    "At least 5 items",
    "Selections until sentinel",
    "Prints item after selection",
    "Quantity on receipt",
    "Running subtotal",
    "Checkout sentinel in menu",
    "Input validation",
    "Subtotal + sales tax",
    "Whole-dollar payment",
    "Change due calculated",
    "Insufficient payment handled",
    '"No change due." message',
    "Correct dollars/coins",
    "Prints counts with denominations",
]

FULL = MAX

STUDENTS = [
    dict(
        name="Raymonet Adeyemi",
        file="adeyemiraymonet_15908_3014534_RA_Final Project Deliverable #2.py",
        theme="For the Culture — TV-pass vending",
        late="No",
        runs="Yes",
        scores=FULL,
        ec="Partial — get_item_price is named item_price",
        summary="Complete run. Rename item_price if extra-credit names must match.",
        feedback=(
            "75/75. For the Culture is a complete vending machine. The menu has six shows, "
            "checkout is G, the bag shows quantities, tax is 6%, payment is whole dollars, "
            "and change is broken into bills and coins.\n\n"
            "Checked: two Abbott Elementary passes were $50.00, tax $3.00, total $53.00. "
            "Paying $53 printed \"No change due.\" Two Martin passes were $30.00, tax $1.80, "
            "total $31.80. A $20 payment was refused, and $40 came back as 8 dollars and 2 dimes. "
            "A bad letter was rejected.\n\n"
            "Before the final: rename item_price to get_item_price if extra credit requires that "
            "exact name. The checkout line says \"Finishing Shopping.\""
        ),
    ),
    dict(
        name="Amaya Anderson",
        file="andersonamaya_8106_3014085_CIS Project 2.py",
        theme="Boogie & Groove Vinyl Vault",
        late="No",
        runs="No",
        scores=(2, 3, 3, 2, 2, 2, 2, 3, 2, 2, 2, 1, 3, 2, 4, 3),
        ec="Named, but the file does not run",
        summary="Does not compile (IndentationError). Points are for code that is written and not yet working.",
        feedback=(
            "38/75. This file does not run. Python stops with an IndentationError around the "
            "payment loop, before any menu appears. The vinyl shop is in the file: five records, "
            "checkout on 6, a cart, 8% tax, a short-payment message, \"No change due.\", and coin math. "
            "Those rows are partial because the behavior is written and cannot be demonstrated.\n\n"
            "Fix this first, in this order:\n"
            "1. Indent the body of amount_due so it belongs to the function. Right now the tax math "
            "sits at the top level and runs on import.\n"
            "2. Indent the coin counting so it is inside make_change. It currently runs at import "
            "and looks for change_due before the function is ever called.\n"
            "3. In print_menu, item[artist] must be item[\"artist\"].\n"
            "4. chocice should be choice, and cart_quantites should be cart_quantities.\n"
            "5. if name == \"_main_\" should be if __name__ == \"__main__\".\n"
            "6. The checkout block is nested inside the cart for-loop. Move choice 6 and choice 7 "
            "out so they sit beside the item selection, not inside it.\n\n"
            "After it starts, run one purchase all the way to coins and compare it with the sample. "
            "The theme and the four extra-credit function names are already there."
        ),
    ),
    dict(
        name="Chelsey Blanton",
        file="blantonchelsey_7891_3014542_Deliverable_2.ipynb",
        theme="Makeup vending machine",
        late="No",
        runs="Yes",
        scores=FULL,
        ec="Yes — all four functions",
        summary="Complete. Money is tracked in cents, so the coin count is exact.",
        feedback=(
            "75/75. The makeup machine is complete, and prices are stored in cents, which keeps "
            "the coin count exact.\n\n"
            "Checked: two lipsticks were $37.00, tax $3.29, total $40.29. A $10 payment was refused. "
            "$50 came back as 9 dollars, 2 quarters, 2 dimes, and 1 penny. A bad letter was rejected "
            "and the menu came back. Checkout with an empty cart prints \"Nothing selected.\" and exits.\n\n"
            "This is ready for the November 22 final. All four extra-credit functions are present."
        ),
    ),
    dict(
        name="Ashleigh Byles",
        file="bylesashleigh_7578_3014611_deliverable_number_2.py",
        theme="Campus Medical & RX Pharmacy",
        late="No",
        runs="No",
        scores=(5, 3, 3, 5, 4, 5, 2, 3, 5, 5, 4, 3, 6, 4, 8, 7),
        ec="Yes — file does not start until the last character is deleted",
        summary="Score is for the program after deleting the trailing backslash. Submitted file does not start.",
        feedback=(
            "72/75 for the program. The file you uploaded does not run. The last line is main()\\ "
            "and that backslash is a syntax error, so Python never starts the pharmacy. Delete the backslash.\n\n"
            "With that character removed, the rest checked out. Two Ibuprofen (A1) were $6.50, "
            "Georgia tax $0.26, total $6.76. A $1 payment was refused with the amount still owed. "
            "$20 came back as 13 dollars, 2 dimes, and 4 pennies. A bad code was rejected. "
            "The receipt shows the quantity. \"No change due.\" is in make_change for an exact payment.\n\n"
            "The 3-point gap is the running subtotal. After each pick you print the item you just "
            "chose, and the receipt at the end is right, but the shopper never sees an updated cart "
            "total while they are still selecting. Print a Total line after every selection.\n\n"
            "If this checkpoint only awards points to a file that runs, the uploaded file is a 0 "
            "until that backslash is gone. The 72 above is the score of the program once it starts."
        ),
    ),
    dict(
        name="Saraina Christopher",
        file="christophersaraina_11590_3011506_blush_and_flow_boutique_saraina_christopher_final_project_deliverable_2.py",
        theme="Blush & Flow Boutique",
        late="No",
        runs="Yes",
        scores=(5, 3, 3, 5, 4, 5, 5, 3, 5, 5, 4, 3, 6, 2, 0, 0),
        ec="No",
        summary="Parts 1 and 2 are complete. Change is one dollar amount, with no coins.",
        feedback=(
            "58/75. Blush & Flow completes the menu, the cart, the tax, and the payment. "
            "It does not dispense coins.\n\n"
            "Checked: the menu prints at the start and after each pick, with five items and "
            "checkout on F. Two Regular Pads were $4.50, tax $0.18, total $4.68. The bag showed "
            "(2) and the running total. A bad letter was rejected. A $1 payment was rejected, "
            "and $10 produced \"Change due: $5.32\".\n\n"
            "Before the final, add the change breakdown from the sample. Convert the change to "
            "cents and print how many dollars, quarters, dimes, nickels, and pennies that is. "
            "$5.32 is 5 dollars, 1 quarter, 1 nickel, and 2 pennies. When the payment equals the "
            "total, print \"No change due.\" The current line \"Change due: $0.00\" is a different "
            "sentence, so that row is partial.\n\n"
            "The four extra-credit functions are not in this file. Each one is 5 points on the "
            "final, separate from this 75. print_menu, get_item_price, amount_due, and make_change "
            "match the pieces you already have. Move them into functions."
        ),
    ),
    dict(
        name="Nia Givens",
        file="givensnia_7986_3014536_Vending_Machine_Project.ipynb",
        theme="The Swedish Candy Shop",
        late="No",
        runs="Yes",
        scores=FULL,
        ec="Yes — all four functions",
        summary="Complete, and the output follows the sample layout.",
        feedback=(
            "75/75. The Swedish Candy Shop follows the sample layout and the purchase checked out.\n\n"
            "Checked: two Swedish Fish were $6.00, tax $0.24, total $6.24. A $1 payment was refused "
            "and the message said $5.24 was still owed. $20 came back as 13 dollars, 3 quarters, and "
            "1 penny. A bad letter was rejected. Checkout with an empty cart stays on the menu.\n\n"
            "This is ready for the final. All four extra-credit functions are present."
        ),
    ),
    dict(
        name="Gabrielle Glass",
        file="glassgabrielle_7559_3014400_project_2_glass.py",
        theme="The Glow Station",
        late="No",
        runs="Yes",
        scores=FULL,
        ec="Partial — payment is collected in get_payment, not inside amount_due",
        summary="Complete. Fix the Toothpase label, and move payment into amount_due for extra credit.",
        feedback=(
            "75/75. The Glow Station completes every rubric row, and the customer can enter a "
            "quantity instead of pressing the item once per unit.\n\n"
            "Checked: three deodorants were $9.00, Atlanta tax $0.63, total $9.63. A short payment "
            "was refused and had to be entered again in full. $20 came back as 10 dollar bills, "
            "1 quarter, 1 dime, and 2 pennies. Item 9 was rejected. Prices are stored in cents.\n\n"
            "Before the final: the menu says \"Toothpase.\" Extra credit asked amount_due to collect "
            "the payment and return the change. Yours prints the total, and get_payment takes the "
            "money. Fold the payment loop into amount_due if you want that function's 5 points."
        ),
    ),
    dict(
        name="Kaia Hall",
        file="hallkaia_7092_3013904_Kaia_Hall_Final_Project_Deliverable_2.ipynb",
        theme="Kaia's Koncessions",
        late="No",
        runs="Yes",
        scores=FULL,
        ec="Yes — all four functions",
        summary="Complete on a real order. Empty checkout crashes with NameError.",
        feedback=(
            "75/75. A real order runs correctly, including tax and coins.\n\n"
            "Checked: three Twisted Elix'r were $9.00, tax $0.80, total $9.80. A $1 payment was "
            "refused. $10 came back as 2 dimes, with the other denominations printed as zero. "
            "A letter instead of an item number was rejected. \"No change due.\" is printed when "
            "the change is zero.\n\n"
            "Fix this before the final demo. Checkout with an empty cart still calls "
            "make_change(change), and change was never set, so the program stops with "
            "NameError: name 'change' is not defined. Call make_change only in the branch that "
            "took a payment. The banner spells the shop \"Konsessions\" in one place and "
            "\"Koncessions\" in another."
        ),
    ),
    dict(
        name="Egypt Haricha",
        file="harichaegypt_11900_3014527_Egypt_H deliv2.py",
        theme="Juicy Joy",
        late="No",
        runs="Yes",
        scores=FULL,
        ec="Yes — all four functions",
        summary="Complete.",
        feedback=(
            "75/75. Juicy Joy is complete.\n\n"
            "Checked: two Glow Getters were $11.00, tax $0.98, total $11.98. The cart showed "
            "the quantity and a running subtotal, and the menu printed again. A bad letter was "
            "rejected. A short payment was refused. $20 came back as 8 dollars and 2 pennies. "
            "\"No change due.\" is printed when the change in cents is zero.\n\n"
            "This is ready for the final. All four extra-credit functions are present."
        ),
    ),
    dict(
        name="Kelsey Harpe",
        file="harpekelsey_7938_3009596_Project_2_Deliverable_2_(Harpe_House) (1).ipynb",
        theme="Harpe House Fragrances — custom perfume",
        late="No",
        runs="Yes",
        scores=(5, 3, 3, 5, 4, 5, 2, 3, 5, 5, 4, 3, 6, 4, 8, 7),
        ec="Yes — all four functions",
        summary="Custom blend works through coins. Dollar subtotal appears only at checkout.",
        feedback=(
            "72/75. Harpe House is a custom perfume blend rather than a row of fixed products, "
            "and the payment path works.\n\n"
            "Checked: a 0.5 oz vanilla in a travel bottle was $9.00, tax $0.36, total $9.36. "
            "$5 was refused. $20 came back as 10 dollars, 2 quarters, 1 dime, and 4 pennies. "
            "Bad bottle numbers, a sixth fragrance, and a blend that does not fill the bottle "
            "are all rejected. \"No change due.\" is printed when change is zero. The receipt "
            "shows each note in ounces, which is the quantity for this theme. Five fragrances "
            "are on the menu, and 6 is the checkout sentinel.\n\n"
            "The 3 points off are the running subtotal. The dollar total appears on the order "
            "screen after the blend is finished. While the customer is still choosing notes, "
            "print a running dollar subtotal. The two time.sleep calls pause the program for "
            "about five seconds during a demo. You can leave them, but expect the wait."
        ),
    ),
    dict(
        name="Tori Jarrett",
        file="jarretttori_8514_3012391_tori_jarrett_beauty_bar_final.py",
        theme="The Beauty Bar",
        late="No",
        runs="Yes",
        scores=(5, 3, 3, 5, 4, 5, 2, 3, 5, 5, 4, 3, 6, 4, 8, 7),
        ec="Yes — all four functions",
        summary="Strong money handling. Cart lines update, and there is no single subtotal until checkout.",
        feedback=(
            "72/75. The Beauty Bar has the cleanest money handling in the set. Tax uses Decimal, "
            "and each whole-dollar deposit is added to what was already inserted.\n\n"
            "Checked: two lip glosses showed \"Lip Gloss x 2 = $10.00\" on the cart. Tax was $0.89, "
            "total $10.89. Inserting $1 printed the $9.89 still owed. Inserting $20 more counted "
            "as $21 paid and came back as one $10 bill, one dime, and one penny. A bad entry was "
            "rejected. \"No change due.\" is printed when the change is zero.\n\n"
            "The 3 points off are the running subtotal of the whole cart. Each line shows its own "
            "total. With two different products, the shopper has to add the lines. Put one Total "
            "under the cart before checkout. That is the only gap."
        ),
    ),
    dict(
        name="Mikayla Jones",
        file="jonesmikayla_7590_3014030_Project_2_Deliverable_2.ipynb",
        theme="The Love We Give — romance bookstore",
        late="No",
        runs="Yes",
        scores=FULL,
        ec="Yes — all four functions",
        summary="Complete.",
        feedback=(
            "75/75. The Love We Give bookstore is complete.\n\n"
            "Checked: two copies of Seven Days in June were $30.00, tax $1.20, total $31.20. "
            "The current subtotal and the quantity printed after each book. Book 9 was rejected. "
            "A $1 payment was refused. $40 came back as 8 dollar bills, 3 quarters, and 1 nickel. "
            "An empty checkout says no books were purchased and does not ask for money.\n\n"
            "This is ready for the final. All four extra-credit functions are present."
        ),
    ),
    dict(
        name="Zaleigha Kelley",
        file="kelleyzaleigha_15774_3013829_PocketPerfumesVending.ipynb",
        theme="Pocket Perfumes",
        late="No",
        runs="Yes",
        scores=(5, 3, 3, 5, 4, 5, 2, 3, 5, 5, 4, 3, 6, 4, 8, 7),
        ec="Yes — all four functions",
        summary="Tax and coins are correct. The cart total is not shown until the receipt.",
        feedback=(
            "72/75. Pocket Perfumes calculates tax and change correctly.\n\n"
            "Checked: two Vanillas were $24.00, tax $0.96, total $24.96. After each pick the "
            "program printed the perfume and \"Quantity selected: 2\", then the menu again. "
            "A bad number was rejected. A short payment was refused. $40 came back as one $10 bill, "
            "one $5 bill, and 4 pennies. The receipt says \"Vanilla x 2\".\n\n"
            "The 3 points off are the running subtotal. The shopper does not see the other items "
            "in the bag, or a dollar total, until checkout. After each selection, print the whole "
            "cart and a Total line, the way the sample does. Put the price on the receipt line as well."
        ),
    ),
    dict(
        name="Kristin Martin",
        file="martinkristin_11484_3014016_vending_machine_project.py",
        theme="Study Break Vending",
        late="No",
        runs="Yes",
        scores=FULL,
        ec="Yes — all four functions",
        summary="Complete on a normal payment. A letter at the payment prompt crashes the program.",
        feedback=(
            "75/75. Study Break Vending completes a normal purchase.\n\n"
            "Checked: two Hot Chips were $4.50, tax $0.18, total $4.68. The cart listed the "
            "quantity and a running subtotal. A bad letter was rejected and the menu reprinted. "
            "A $1 payment was refused. $10 came back as 5 dollars, 1 quarter, 1 nickel, and 2 pennies. "
            "\"No change due.\" is printed when change is zero.\n\n"
            "Fix this before the final, even though it was not deducted here. Payment is "
            "int(input(...)) with no check. Typing a letter or 10.50 stops the program with "
            "ValueError. Reject that input and ask again, the same way a bad menu letter is rejected. "
            "A normal whole-dollar payment already works, which is why this row stayed full."
        ),
    ),
    dict(
        name="Tedesia McGuffie",
        file="mcguffietedesia_7097_3013823_project 2 alg. 2.py",
        theme="Bundles & Pout",
        late="No",
        runs="Yes",
        scores=FULL,
        ec="Yes — all four functions",
        summary="Complete on a normal payment. A letter at the payment prompt crashes the program.",
        feedback=(
            "75/75. Bundles & Pout completes a normal purchase, including a larger total.\n\n"
            "Checked: two 16-inch body-wave bundles were $130.00, tax $5.20, total $135.20. "
            "The cart showed quantity and a running subtotal. A bad code was rejected. "
            "$10 was refused. $200 came back as 64 dollars, 3 quarters, and 1 nickel. "
            "\"No change due.\" is printed when change is zero. The receipt is printed after the coins.\n\n"
            "Same fix as a few classmates, and it was not deducted because a whole-dollar payment "
            "works. int(input(...)) on the payment line crashes if the customer types a letter or "
            "cents. Catch that and ask again before the final demo."
        ),
    ),
    dict(
        name="Alexandra Mereu",
        file="mereusalexandra_8517_3014571_Alex's_Crave_Cave.ipynb",
        theme="Alex's Crave Cave",
        late="No",
        runs="Yes",
        scores=FULL,
        ec="Yes — all four functions",
        summary="Complete. Deposits accumulate, and cancel refunds what was already inserted.",
        feedback=(
            "75/75. Alex's Crave Cave is complete, and the payment behaves like a vending machine: "
            "each deposit is added, and C cancels and refunds what was already inserted.\n\n"
            "Checked: two Cool Ranch Doritos were $3.00, tax $0.12, total $3.12. The cart and the "
            "running subtotal updated, and the menu reprinted. A bad letter was rejected. "
            "Inserting $1 printed the $2.12 still owed. Inserting $10 more counted as $11 paid "
            "and came back as 7 dollars, 3 quarters, 1 dime, and 3 pennies.\n\n"
            "This is ready for the final. All four extra-credit functions are present."
        ),
    ),
    dict(
        name="Maya Moore",
        file="mooremaya_8088_3013703_final_project.py",
        theme="Superpower Vending Machine",
        late="No",
        runs="Yes",
        scores=(5, 3, 3, 2, 2, 2, 2, 3, 5, 5, 4, 3, 3, 2, 0, 0),
        ec="No",
        summary="Menu and tax work. The first selection is ignored, the bag has no item names, and there are no coins.",
        feedback=(
            "44/75. The superpower menu, the five prices, checkout on F, and 6% tax are in place. "
            "The selection loop, the receipt, and the change are not.\n\n"
            "Checked, and these are the defects:\n"
            "1. The first selection is thrown away. The program reads a selection, then the loop "
            "immediately reads another one before it looks at the first. Entering A, then D, then F "
            "bought only Flight at $10. The invisibility choice never reached the bag. Read the next "
            "selection at the bottom of the loop, after the current one has been processed.\n"
            "2. The bag prints \"(1) @ $75 per day\" with no power name. Put the name on that line "
            "and on the receipt. That is why the item line and the quantity line are partial.\n"
            "3. There is no coin breakdown. Change is one number, \"Your change is $0.50.\" "
            "Print dollars, quarters, dimes, nickels, and pennies. $0.50 is 2 quarters.\n"
            "4. Exact payment prints \"Payment accepted\" rather than \"No change due.\"\n"
            "5. A short payment prints \"Your new total is $59.50\" and then ignores the money. "
            "On a $79.50 total, $20 followed by $80 returned $0.50 in change, so the $20 was not "
            "kept and the total was still $79.50. Either subtract the deposit from the amount owed, "
            "or tell the customer to enter the full amount again. Do not call the remainder a new total "
            "unless the next payment is compared with that remainder.\n"
            "6. Checkout crashes if F is chosen before any counted item, because tax was never set "
            "(NameError). A letter at the payment prompt also crashes, because payment uses int() "
            "with no check.\n\n"
            "The running subtotal is updated in a variable and only printed at checkout. Print it "
            "on the bag after each power. The four extra-credit functions are not set up as the "
            "assignment named them."
        ),
    ),
    dict(
        name="Milaya Phillip",
        file="phillipmilaya_3919_3009586_comp_sci_project.py",
        theme="2nd Generation mocktail shop",
        late="No",
        runs="Yes",
        scores=(5, 3, 3, 5, 4, 5, 5, 3, 5, 5, 4, 3, 6, 0, 8, 7),
        ec="Yes — all four functions",
        summary="Complete except the required \"No change due.\" sentence.",
        feedback=(
            "71/75. 2nd Generation completes the menu, the cart, the tax, and the coins. "
            "The missing row is the exact sentence for a zero change.\n\n"
            "Checked: two Sorrel Sunsets were $17.00, tax $0.68, total $17.68. The cart showed "
            "the quantity and a current subtotal. Drink 9 was rejected. $1 was refused. "
            "$20 came back as 2 dollars, 1 quarter, 1 nickel, and 2 pennies. Checkout is the "
            "word \"checkout\" on the menu, and an empty cart will not check out.\n\n"
            "When the payment matches the total, the program prints Dollars: 0, Quarters: 0, "
            "and the rest of the zeros. It never prints \"No change due.\" Add that sentence "
            "when change is zero, and skip the zero coin lines. That is the only deducted row. "
            "All four extra-credit functions are present."
        ),
    ),
    dict(
        name="Makaila Pierson",
        file="piersonmakaila_11420_3013541_deliverable2.ipynb",
        theme="Box of Beauty",
        late="No",
        runs="Yes",
        scores=FULL,
        ec="Yes — all four functions",
        summary="Complete.",
        feedback=(
            "75/75. Box of Beauty is complete.\n\n"
            "Checked: two lip glosses were $10.00, tax $0.89, total $10.89. The cart showed "
            "the quantity and a running subtotal. A bad letter was rejected. A $1 payment was "
            "refused. $20 came back as 9 dollars, 1 dime, and 1 penny. \"No change due.\" is "
            "printed when the change is zero. An empty cart exits without asking for money.\n\n"
            "Optional polish: after \"No change due.\", make_change still prints a zero for every "
            "coin. You can skip those lines. Otherwise this is ready for the final."
        ),
    ),
    dict(
        name="Gabrielle Rowe",
        file="rowegabrielle_7765_3014393_gabriellerowe_2.py",
        theme="Build-A-Bae",
        late="No",
        runs="Yes",
        scores=(2, 3, 3, 5, 4, 5, 5, 3, 5, 5, 4, 3, 6, 4, 8, 7),
        ec="No. Last line discloses ChatGPT helped write portions of the code.",
        summary="Purchase, tax, and coins work. Opening menu lists categories, not priced items.",
        feedback=(
            "72/75. Build-A-Bae completes the purchase, the tax, and the coins.\n\n"
            "Checked: the 5'0–5'5 height trait was $3.00, tax $0.27, total $3.27. The cart showed "
            "\"5'0-5'5 Height x 1\" and a subtotal. A bad category was rejected. A short payment "
            "was refused. $10 came back as 6 dollars, 2 quarters, 2 dimes, and 3 pennies. "
            "\"No change due.\" is in the code for an exact payment. There are more than five traits.\n\n"
            "The 3 points off are the menu at the start. The first screen lists Height, Personality, "
            "Appearance, Relationship Traits, and Lifestyle, with no prices. The traits and prices "
            "appear only after a category is chosen. Print the items and their prices on the opening "
            "menu. Checkout on F can stay where it is.\n\n"
            "The last line of the file says ChatGPT was used to help develop, organize, and write "
            "portions of the code. There are no extra-credit functions in this file."
        ),
    ),
    dict(
        name="Nia Scott",
        file="scottnia_LATE_8523_3014765_Untitled13 (1).ipynb",
        theme="Pretty Girl Essentials",
        late="Yes",
        runs="Yes",
        scores=FULL,
        ec="Yes — all four functions",
        summary="Complete. Filename is marked LATE. No late penalty applied in this score.",
        feedback=(
            "75/75. Pretty Girl Essentials is complete. The uploaded filename is marked LATE. "
            "This score does not include a late penalty. That decision stays with the instructor.\n\n"
            "Checked: two lip glosses were $10.00, tax $0.89, total $10.89. The cart showed the "
            "quantity and a running subtotal. A bad letter was rejected. $1 was applied and the "
            "program said $9.89 was still owed. Another $20 brought the payment to $21 and came "
            "back as 10 dollars, 1 dime, and 1 penny. An empty checkout exits cleanly. "
            "\"No change due.\" is printed when change is zero.\n\n"
            "The program itself is ready for the final."
        ),
    ),
    dict(
        name="Cara Virgo",
        file="virgocara_8535_3014573_project_2_deliverable_2.py",
        theme="Immunity Boost Station",
        late="No",
        runs="Yes",
        scores=FULL,
        ec="Yes — all four functions",
        summary="Complete. Deposits accumulate.",
        feedback=(
            "75/75. Immunity Boost Station is complete.\n\n"
            "Checked: two Elderberry Gummies were $16.00, tax $1.42, total $17.42. The cart and "
            "the subtotal updated after each item. A bad letter was rejected. $1 was kept and the "
            "remaining balance printed. Another $20 brought the payment to $21 and came back as "
            "3 dollars, 2 quarters, 1 nickel, and 3 pennies. An empty checkout exits without "
            "asking for money. \"No change due.\" is printed when the change in cents is zero.\n\n"
            "This is ready for the final. All four extra-credit functions are present."
        ),
    ),
    dict(
        name="Imani Watson",
        file="watsonimani_12174_3014036_imani'sBookstore.py",
        theme="Imani's Bookstore & Cafe",
        late="No",
        runs="Yes",
        scores=FULL,
        ec="Yes — all four functions",
        summary="Complete. Largest menu, with a quantity prompt on each item.",
        feedback=(
            "75/75. Imani's Bookstore & Cafe is complete, with 13 items across books and the cafe.\n\n"
            "Checked: two copies of Yellowface were $36.00, tax $1.80 (5%), total $37.80. "
            "The program asks how many, rejects a bad quantity, and prints the bag with a running "
            "subtotal. A bad letter was rejected. A $10 payment was refused. $50 came back as "
            "12 dollars and 2 dimes. An empty checkout stays on the menu. \"No change due.\" is "
            "printed when the change in cents is zero.\n\n"
            "This is ready for the final. All four extra-credit functions are present."
        ),
    ),
]


def check_scores():
    assert len(STUDENTS) == 23
    lasts = [s["name"].split()[-1] for s in STUDENTS]
    assert lasts == sorted(lasts), lasts
    for s in STUDENTS:
        scores = s["scores"]
        assert len(scores) == 16, s["name"]
        for i, value in enumerate(scores):
            allowed = {0, PARTIAL[i], MAX[i]}
            assert value in allowed, (s["name"], LABELS[i], value, allowed)
        s["expected"] = sum(scores)


def build_workbook():
    check_scores()
    wb = Workbook()

    navy = "1F4E79"
    teal = "0F6E6E"
    pale = "E7EEF5"
    pale_teal = "E5F4F3"
    yellow = "FFF2CC"
    green = "E2EFDA"
    red = "FCE4EC"
    orange = "FDE9D9"
    white = "FFFFFF"
    line = Border(
        left=Side(style="thin", color="D0D7E2"),
        right=Side(style="thin", color="D0D7E2"),
        top=Side(style="thin", color="D0D7E2"),
        bottom=Side(style="thin", color="D0D7E2"),
    )
    title_font = Font(name="Arial", size=16, bold=True, color=white)
    head_font = Font(name="Arial", size=9, bold=True, color=white)
    label_font = Font(name="Arial", size=11, bold=True, color=navy)
    body = Font(name="Arial", size=10)
    small = Font(name="Arial", size=9)
    blue = Font(name="Arial", size=10, color="0000FF")
    blue_bold = Font(name="Arial", size=10, bold=True, color="0000FF")
    black_bold = Font(name="Arial", size=10, bold=True)
    wrap = Alignment(wrap_text=True, vertical="center")
    wrap_top = Alignment(wrap_text=True, vertical="top")
    center = Alignment(wrap_text=True, vertical="center", horizontal="center")

    # ----- Cover -----
    cover = wb.active
    cover.title = "Cover"
    cover.sheet_properties.tabColor = navy
    cover.page_setup.orientation = "landscape"
    cover.page_setup.fitToPage = True
    cover.page_setup.fitToWidth = 1
    cover.page_setup.fitToHeight = 1
    cover.sheet_view.showGridLines = False
    cover.oddHeader.left.text = "Python vending-machine checkpoint"
    cover.oddFooter.left.text = "23 submissions  |  scored /75  |  due to client Nov 11, 2026"
    cover.oddFooter.right.text = "Page &P of &N"

    cover.merge_cells("B2:G2")
    cover["B2"] = "Python vending-machine checkpoint"
    cover["B2"].font = title_font
    cover["B2"].fill = PatternFill("solid", fgColor=navy)
    cover["B2"].alignment = Alignment(vertical="center", indent=1)
    cover.row_dimensions[2].height = 32

    cover.merge_cells("B3:G3")
    cover["B3"] = "Deliverable 2 of the intro vending-machine project  ·  23 programs  ·  scored on the 75-point code rubric"
    cover["B3"].font = Font(name="Arial", size=10, italic=True, color="333333")
    cover["B3"].alignment = Alignment(vertical="center", indent=1)
    cover.row_dimensions[3].height = 20

    facts = [
        ("Client", "S W  ·  Python Grader/TA  ·  milestone due Wednesday, November 11, 2026"),
        ("Final due", "November 22, 2026, before 11:59pm. This packet is the checkpoint, so the comments are written to paste into Canvas."),
        ("What was scored", "The screenshot rubric only: Part 1 menu and a selection (25), Part 2 many selections, total, and payment (25), Part 3 dispense change (25)."),
        ("What was not scored", "The 25-point algorithm worksheet is not in the zip. Extra-credit functions are noted and are not added into the 75."),
        ("Class size", "The offer said roughly 32 students. This zip has 23 files, so about 9 students are not here."),
        ("Late work", "Nia Scott's filename is marked LATE. The score is for the program. No late penalty is applied."),
        ("Files that do not start", "Amaya Anderson (IndentationError) and Ashleigh Byles (a trailing backslash on the last line). Anderson is scored on written attempts. Byles is scored as the program runs once that character is deleted. Both are flagged in Runs."),
        ("How a row was scored", "Full, Partial, or Missing, using only the point values on the screenshot. A normal purchase was run for every file that starts. Coin counts were checked against the change that purchase produced."),
        ("Where to read", "Gradebook holds the 16 scores and the formulas. Feedback holds the Canvas comment for each student. Notes holds the scoring rules."),
    ]
    cover["B5"] = "For the instructor"
    cover["B5"].font = label_font
    for i, (label, text) in enumerate(facts):
        r = 6 + i
        cover.cell(r, 2, label).font = Font(name="Arial", size=10, bold=True, color=navy)
        cover.cell(r, 2).alignment = Alignment(wrap_text=True, vertical="center")
        cover.cell(r, 2).fill = PatternFill("solid", fgColor=pale)
        cover.merge_cells(start_row=r, start_column=3, end_row=r, end_column=7)
        cover.cell(r, 3, text).font = body
        cover.cell(r, 3).alignment = wrap
        cover.row_dimensions[r].height = 32

    cover["B16"] = "Score snapshot"
    cover["B16"].font = label_font
    headers = ["Result", "Students", "Names"]
    for c, h in enumerate(headers, 2):
        cell = cover.cell(17, c, h)
        cell.font = head_font
        cell.fill = PatternFill("solid", fgColor=teal)
        cell.alignment = center
    # Snapshot formulas filled after the gradebook exists. Placeholders here, linked below.
    snapshot_labels = [
        "75 / 75",
        "70–74",
        "Under 70",
        "Does not run as submitted",
        "Marked late",
        "Class average",
    ]
    for i, label in enumerate(snapshot_labels):
        r = 18 + i
        cover.cell(r, 2, label).font = black_bold
        cover.cell(r, 2).alignment = Alignment(vertical="center")
        cover.cell(r, 2).fill = PatternFill("solid", fgColor=pale_teal)
        cover.cell(r, 3).font = black_bold
        cover.cell(r, 3).alignment = center
        cover.cell(r, 3).fill = PatternFill("solid", fgColor=pale_teal)
        cover.merge_cells(start_row=r, start_column=4, end_row=r, end_column=7)
        cover.cell(r, 4).font = body
        cover.cell(r, 4).alignment = wrap
        cover.row_dimensions[r].height = 22

    cover["B25"] = "Scores in blue are entered grades. Totals, the average, and this snapshot are formulas."
    cover["B25"].font = Font(name="Arial", size=9, italic=True, color="555555")
    cover.merge_cells("B25:G25")

    cover.column_dimensions["A"].width = 3
    cover.column_dimensions["B"].width = 28
    cover.column_dimensions["C"].width = 18
    for col in "DEFG":
        cover.column_dimensions[col].width = 22
    cover.row_dimensions[17].height = 18
    cover.auto_filter.ref = "B17:D23"
    cover.auto_filter.ref = None
    cover.oddHeader.center.text = ""
    cover.print_title_rows = "1:3"
    cover.page_setup.paperSize = cover.PAPERSIZE_TABLOID
    cover.sheet_view.zoomScale = 110
    cover.freeze_panes = "B6"

    # ----- Gradebook -----
    gb = wb.create_sheet("Gradebook", 1)
    gb.sheet_properties.tabColor = teal
    gb.page_setup.orientation = "landscape"
    gb.page_setup.fitToPage = True
    gb.page_setup.fitToWidth = 1
    gb.page_setup.fitToHeight = 1
    gb.page_setup.paperSize = gb.PAPERSIZE_TABLOID
    gb.page_setup.horizontalCentered = True
    gb.oddHeader.left.text = "Vending-machine checkpoint gradebook"
    gb.oddFooter.left.text = "Blue cells are entered scores  ·  black cells are formulas"
    gb.oddFooter.right.text = "Page &P of &N"
    gb.sheet_view.zoomScale = 110
    gb.sheet_properties.pageSetUpPr.fitToPage = True
    gb.page_setup.fitToWidth = 1
    gb.page_setup.fitToHeight = 1
    gb.print_title_rows = "1:4"
    gb.page_setup.horizontalCentered = True
    gb.sheet_view.view = "pageBreakPreview"
    gb.sheet_view.view = "normal"
    gb.oddHeader.right.text = "Out of 75"

    gb.merge_cells("A1:Z1")
    gb["A1"] = "Vending-machine checkpoint  ·  75 points  ·  23 students"
    gb["A1"].font = title_font
    gb["A1"].fill = PatternFill("solid", fgColor=navy)
    gb["A1"].alignment = Alignment(vertical="center", indent=1)
    gb.row_dimensions[1].height = 28

    gb.merge_cells("A2:Z2")
    gb["A2"] = (
        "Entered scores use only Full, Partial, or 0 from the client screenshot. "
        "Part totals and the total are formulas. Extra credit is a note and is not in the total. "
        "Nia Scott is flagged late with no penalty in this total. "
        "See Notes for the rule behind each partial."
    )
    gb["A2"].font = Font(name="Arial", size=9, italic=True, color="333333")
    gb["A2"].alignment = Alignment(wrap_text=True, vertical="center", indent=1)
    gb.row_dimensions[2].height = 28

    base_headers = ["Student", "File", "Late", "Runs"]
    # columns: A-D identity, E-J part1, K part1 total, L-Q part2, R part2 total, S-V part3, W part3 total, X total, Y EC, Z summary
    part_fills = {
        "p1": "1F4E79",
        "p2": "0F6E6E",
        "p3": "7B2D4B",
    }
    headers = (
        base_headers
        + LABELS[:6]
        + ["Part 1  /25"]
        + LABELS[6:12]
        + ["Part 2  /25"]
        + LABELS[12:]
        + ["Part 3  /25", "Total  /75", "Extra credit (not in the 75)", "One-line note"]
    )
    max_row_values = (
        ["", "", "", ""]
        + list(MAX[:6])
        + [25]
        + list(MAX[6:12])
        + [25]
        + list(MAX[12:])
        + [25, 75, "", ""]
    )
    for c, h in enumerate(headers, 1):
        cell = gb.cell(3, c, h)
        cell.font = head_font
        cell.alignment = center
        if c <= 4:
            cell.fill = PatternFill("solid", fgColor="334155")
        elif c <= 11:
            cell.fill = PatternFill("solid", fgColor=part_fills["p1"])
        elif c <= 18:
            cell.fill = PatternFill("solid", fgColor=part_fills["p2"])
        elif c <= 23:
            cell.fill = PatternFill("solid", fgColor=part_fills["p3"])
        elif c == 24:
            cell.fill = PatternFill("solid", fgColor=navy)
        else:
            cell.fill = PatternFill("solid", fgColor="334155")
    gb.row_dimensions[3].height = 52

    for c, value in enumerate(max_row_values, 1):
        cell = gb.cell(4, c, "Full marks" if c == 1 else value)
        cell.font = Font(name="Arial", size=8, italic=True, color="666666")
        cell.alignment = center
        cell.fill = PatternFill("solid", fgColor="F4F6F8")
    gb.row_dimensions[4].height = 16

    first = 5
    for i, s in enumerate(STUDENTS):
        r = first + i
        gb.cell(r, 1, s["name"]).font = Font(name="Arial", size=10, bold=True)
        gb.cell(r, 2, s["file"]).font = small
        gb.cell(r, 3, s["late"]).font = blue
        gb.cell(r, 4, s["runs"]).font = blue
        # scores land in E-J (5-10), L-Q (12-17), S-V (19-22)
        slots = list(range(5, 11)) + list(range(12, 18)) + list(range(19, 23))
        for col, value in zip(slots, s["scores"]):
            cell = gb.cell(r, col, value)
            cell.font = blue
            cell.alignment = center
            cell.number_format = "0"
        # formulas
        gb.cell(r, 11, f"=SUM(E{r}:J{r})").font = black_bold
        gb.cell(r, 18, f"=SUM(L{r}:Q{r})").font = black_bold
        gb.cell(r, 23, f"=SUM(S{r}:V{r})").font = black_bold
        gb.cell(r, 24, f"=K{r}+R{r}+W{r}").font = Font(name="Arial", size=12, bold=True)
        gb.cell(r, 25, s["ec"]).font = small
        gb.cell(r, 26, s["summary"]).font = small
        for c in range(1, 27):
            gb.cell(r, c).alignment = wrap if c in (2, 25, 26) else center
            gb.cell(r, c).border = line
            if c in (1, 2, 25, 26):
                gb.cell(r, c).alignment = Alignment(wrap_text=True, vertical="center", horizontal="left")
        gb.cell(r, 1).alignment = Alignment(wrap_text=True, vertical="center", horizontal="left")
        shade = pale if i % 2 == 0 else white
        for c in (1, 2, 3, 4, 25, 26):
            gb.cell(r, c).fill = PatternFill("solid", fgColor=shade)
        gb.row_dimensions[r].height = 48
        # sanity: python sum must match what the formula will compute
        assert sum(s["scores"][:6]) + sum(s["scores"][6:12]) + sum(s["scores"][12:]) == s["expected"]

    last = first + len(STUDENTS) - 1  # 27
    total_row = last + 1
    gb.cell(total_row, 1, "Class").font = Font(name="Arial", size=10, bold=True, color=white)
    gb.cell(total_row, 1).fill = PatternFill("solid", fgColor=navy)
    for col in (11, 18, 23, 24):
        letter = get_column_letter(col)
        cell = gb.cell(total_row, col, f"=AVERAGE({letter}{first}:{letter}{last})")
        cell.font = Font(name="Arial", size=10, bold=True, color=white)
        cell.fill = PatternFill("solid", fgColor=navy)
        cell.number_format = "0.0"
        cell.alignment = center
    gb.cell(total_row, 26, "Averages of the part totals and the total. Inputs above stay in blue.").font = Font(
        name="Arial", size=8, italic=True, color=white
    )
    gb.cell(total_row, 26).fill = PatternFill("solid", fgColor=navy)
    for c in range(1, 27):
        if gb.cell(total_row, c).fill.fgColor is None or gb.cell(total_row, c).value is None:
            gb.cell(total_row, c).fill = PatternFill("solid", fgColor=navy)
            gb.cell(total_row, c).font = Font(name="Arial", size=9, color=white)
    gb.row_dimensions[total_row].height = 22

    count_row = total_row + 2
    gb.cell(count_row, 1, "Students").font = label_font
    gb.cell(count_row, 2, f"=COUNTA(A{first}:A{last})").font = black_bold
    gb.cell(count_row, 2).number_format = "0"
    gb.cell(count_row + 1, 1, "Files that run").font = label_font
    gb.cell(count_row + 1, 2, f'=COUNTIF(D{first}:D{last},"Yes")').font = black_bold
    gb.cell(count_row + 2, 1, "Marked late").font = label_font
    gb.cell(count_row + 2, 2, f'=COUNTIF(C{first}:C{last},"Yes")').font = black_bold
    gb.cell(count_row + 3, 1, "Full credit (75)").font = label_font
    gb.cell(count_row + 3, 2, f"=COUNTIF(X{first}:X{last},75)").font = black_bold
    gb.cell(count_row + 4, 1, "Average").font = label_font
    gb.cell(count_row + 4, 2, f"=AVERAGE(X{first}:X{last})").font = black_bold
    gb.cell(count_row + 4, 2).number_format = "0.0"
    for r in range(count_row, count_row + 5):
        gb.cell(r, 1).font = label_font
        gb.cell(r, 2).alignment = center
        gb.cell(r, 2).fill = PatternFill("solid", fgColor=yellow)

    # conditional formatting on score inputs and total
    score_cols = list(range(5, 11)) + list(range(12, 18)) + list(range(19, 23))
    green_fill = PatternFill("solid", fgColor=green)
    yellow_fill = PatternFill("solid", fgColor=yellow)
    red_fill = PatternFill("solid", fgColor=red)
    green_font = Font(name="Arial", size=10, color="176332")
    amber_font = Font(name="Arial", size=10, color="8A5A00")
    red_font = Font(name="Arial", size=10, color="9C1B3C")
    for col in score_cols:
        letter = get_column_letter(col)
        ref = f"{letter}{first}:{letter}{last}"
        # Compare with the max stored on row 4
        gb.conditional_formatting.add(
            ref,
            FormulaRule(formula=[f"{letter}{first}={letter}$4"], fill=green_fill, font=green_font),
        )
        gb.conditional_formatting.add(
            ref,
            CellIsRule(operator="equal", formula=["0"], fill=red_fill, font=red_font),
        )
        gb.conditional_formatting.add(
            ref,
            FormulaRule(
                formula=[f"AND({letter}{first}>0,{letter}{first}<{letter}$4)"],
                fill=yellow_fill,
                font=amber_font,
            ),
        )
    gb.conditional_formatting.add(
        f"X{first}:X{last}",
        CellIsRule(operator="equal", formula=["75"], fill=green_fill, font=Font(name="Arial", size=12, bold=True, color="176332")),
    )
    gb.conditional_formatting.add(
        f"X{first}:X{last}",
        CellIsRule(operator="lessThan", formula=["70"], fill=PatternFill("solid", fgColor=orange), font=Font(name="Arial", size=12, bold=True)),
    )
    gb.conditional_formatting.add(
        f"D{first}:D{last}",
        CellIsRule(operator="equal", formula=['"No"'], fill=red_fill, font=Font(name="Arial", size=10, bold=True, color="9C1B3C")),
    )
    gb.conditional_formatting.add(
        f"C{first}:C{last}",
        CellIsRule(operator="equal", formula=['"Yes"'], fill=yellow_fill, font=Font(name="Arial", size=10, bold=True, color="8A5A00")),
    )

    # Cover snapshot formulas, now that ranges exist
    cover["C18"] = f'=COUNTIF(Gradebook!X{first}:X{last},75)'
    cover["D18"] = f'=TEXTJOIN(", ",TRUE,IF(Gradebook!X{first}:X{last}=75,Gradebook!A{first}:A{last},""))'
    cover["C19"] = f'=COUNTIFS(Gradebook!X{first}:X{last},">=70",Gradebook!X{first}:X{last},"<75")'
    cover["D19"] = f'=TEXTJOIN(", ",TRUE,IF((Gradebook!X{first}:X{last}>=70)*(Gradebook!X{first}:X{last}<75),Gradebook!A{first}:A{last},""))'
    cover["C20"] = f'=COUNTIF(Gradebook!X{first}:X{last},"<70")'
    cover["D20"] = f'=TEXTJOIN(", ",TRUE,IF(Gradebook!X{first}:X{last}<70,Gradebook!A{first}:A{last},""))'
    cover["C21"] = f'=COUNTIF(Gradebook!D{first}:D{last},"No")'
    cover["D21"] = f'=TEXTJOIN(", ",TRUE,IF(Gradebook!D{first}:D{last}="No",Gradebook!A{first}:A{last},""))'
    cover["C22"] = f'=COUNTIF(Gradebook!C{first}:C{last},"Yes")'
    cover["D22"] = f'=TEXTJOIN(", ",TRUE,IF(Gradebook!C{first}:C{last}="Yes",Gradebook!A{first}:A{last},""))'
    cover["C23"] = f"=AVERAGE(Gradebook!X{first}:X{last})"
    cover["C23"].number_format = "0.0"
    cover["D23"] = "Average of the 23 totals. Extra credit is not included."
    for r in range(18, 24):
        cover.cell(r, 3).font = black_bold
        cover.cell(r, 3).alignment = center
        cover.cell(r, 3).fill = PatternFill("solid", fgColor=pale_teal)
        cover.cell(r, 4).font = body
        cover.cell(r, 4).alignment = wrap

    # TEXTJOIN+IF is an array formula. LibreOffice needs it entered as an array.
    # Use a helper approach that LibreOffice can compute without dynamic arrays:
    # build the name lists with CONCAT of IF in a way LO understands... 
    # TEXTJOIN of IF as a dynamic array may become #VALUE! in LibreOffice.
    # Safer: write the name lists as formulas using FILTER which LO also may not support.
    # The skill says never use FILTER/TEXTJOIN without _xlfn, and TEXTJOIN needs _xlfn.TEXTJOIN.
    # Dynamic arrays spill and LO may not fill them.
    # I'll replace the name-list formulas with values computed in Python for the names,
    # and keep the COUNTs and AVERAGE as real formulas. The names are a label of who,
    # derived from the same scores. To stay formula-driven and LO-safe, I'll list names
    # with a chain that doesn't need arrays... that's ugly.
    # Decision: name lists are formulas using _xlfn.TEXTJOIN. If recalc shows #NAME? or #VALUE!,
    # I'll replace those six cells with the Python-built strings and leave a note.
    # Actually the skill says TEXTJOIN works with _xlfn. prefix. Array IF inside TEXTJOIN
    # is a CSE array. LibreOffice often returns #VALUE! for that.
    # I'll put the names in as text built here, and the counts as formulas. Document that
    # the name list is a label matching the Gradebook, and the counts are the live formulas.
    # If someone edits a score, the count updates and the name list can go stale.
    # Better approach: a helper column on Gradebook that is blank, and Cover uses INDEX/MATCH
    # only for counts. I'll add a note "names below are generated from the scores at delivery;
    # the counts are live." And also add helper columns on a hidden calc sheet with
    # IF formulas per student that CONCAT... 
    # Simplest LO-safe live name list: 23 rows of IF on a calc area, then a nested concatenation.
    # CONCAT of 23 IFs works in LO.
    def name_formula(condition_expr):
        parts = []
        for i in range(23):
            r = first + i
            parts.append(f'IF({condition_expr.format(r=r)},Gradebook!A{r}&", ","")')
        # Drop the trailing comma with a LEFT/LEN trick if the string is non-empty.
        joined = "&".join(parts)
        return f'=IF(LEN({joined})=0,"",LEFT({joined},LEN({joined})-2))'

    cover["D18"] = name_formula("Gradebook!X{r}=75")
    cover["D19"] = name_formula("(Gradebook!X{r}>=70)*(Gradebook!X{r}<75)")
    cover["D20"] = name_formula("Gradebook!X{r}<70")
    cover["D21"] = name_formula('Gradebook!D{r}="No"')
    cover["D22"] = name_formula('Gradebook!C{r}="Yes"')
    for r in range(18, 23):
        cover.cell(r, 4).alignment = wrap
        cover.row_dimensions[r].height = 48

    widths = {
        "A": 22, "B": 46, "C": 10, "D": 10,
        "Y": 42, "Z": 55,
    }
    for col in range(1, 27):
        letter = get_column_letter(col)
        gb.column_dimensions[letter].width = widths.get(letter, 14)
    gb.column_dimensions["K"].width = 12
    gb.column_dimensions["R"].width = 12
    gb.column_dimensions["W"].width = 12
    gb.column_dimensions["X"].width = 12
    gb.freeze_panes = "E5"
    gb.auto_filter.ref = f"A3:Z{last}"
    gb.auto_filter.ref = f"A3:Z{last}"
    # Row 4 is the max key inside the filter range. Put the filter on data only by
    # starting at row 3, which will include the max row. Move max labels into the header
    # instead so the filter is students only. Header already says the max in the Notes.
    # Remove row 4 from the filter by setting ref to the header + students, which requires
    # the header to sit directly above the data. I'll keep row 4 and set the filter to A3:Z27,
    # accepting that "max" appears as a filter row the user can hide. Cleaner: don't autofilter
    # across row 4. Set filter from a defined table... openpyxl autofilter includes all rows
    # in the ref. I'll drop autofilter so the max row is not mixed into the student list.
    gb.auto_filter.ref = None
    gb.freeze_panes = "C5"
    gb.page_setup.scale = 40
    gb.sheet_view.zoomScale = 90
    gb.print_options.horizontalCentered = True
    gb.page_margins.left = 0.4
    gb.page_margins.right = 0.4
    gb.page_margins.top = 0.6
    gb.page_margins.bottom = 0.5
    gb.sheet_view.zoomScale = 100

    chart = BarChart()
    chart.type = "col"
    chart.title = "Checkpoint total out of 75"
    chart.y_axis.title = "Points"
    chart.x_axis.title = None
    chart.y_axis.scaling.min = 0
    chart.y_axis.scaling.max = 75
    chart.style = 10
    chart.legend = None
    data = Reference(gb, min_col=24, min_row=first, max_row=last)
    cats = Reference(gb, min_col=1, min_row=first, max_row=last)
    chart.add_data(data, titles_from_data=False)
    chart.set_categories(cats)
    chart.shape = 4
    chart.y_axis.majorGridlines = None
    chart.gapWidth = 40
    data_labels = DataLabelList()
    data_labels.showVal = False
    chart.dataLabels = data_labels
    chart.width = 30
    chart.height = 8
    cover.add_chart(chart, "B26")

    # ----- Feedback -----
    fb = wb.create_sheet("Feedback", 2)
    fb.sheet_properties.tabColor = "7B2D4B"
    fb.page_setup.orientation = "portrait"
    fb.page_setup.fitToPage = True
    fb.page_setup.fitToWidth = 1
    fb.page_setup.fitToHeight = 0
    fb.page_setup.paperSize = fb.PAPERSIZE_TABLOID
    fb.page_setup.fitToHeight = False
    fb.oddHeader.left.text = "Canvas comments  ·  paste one student at a time"
    fb.oddFooter.right.text = "Page &P of &N"
    fb.sheet_view.zoomScale = 110
    fb.print_title_rows = "1:3"
    fb.page_setup.horizontalCentered = True
    fb.freeze_panes = "A4"

    fb.merge_cells("A1:E1")
    fb["A1"] = "Canvas comments"
    fb["A1"].font = title_font
    fb["A1"].fill = PatternFill("solid", fgColor="7B2D4B")
    fb["A1"].alignment = Alignment(vertical="center", indent=1)
    fb.row_dimensions[1].height = 28
    fb.merge_cells("A2:E2")
    fb["A2"] = (
        "Written to the student. The score matches Gradebook column X. "
        "Paste the comment cell into Canvas. The November 22 final is the deadline named in the comments."
    )
    fb["A2"].font = Font(name="Arial", size=9, italic=True)
    fb["A2"].alignment = Alignment(wrap_text=True, vertical="center", indent=1)
    fb.row_dimensions[2].height = 28
    for c, h in enumerate(["Student", "Score", "Theme", "Paste into Canvas", "Extra credit"], 1):
        cell = fb.cell(3, c, h)
        cell.font = head_font
        cell.fill = PatternFill("solid", fgColor="7B2D4B")
        cell.alignment = center
    fb.row_dimensions[3].height = 18
    for i, s in enumerate(STUDENTS):
        r = 4 + i
        src = first + i
        fb.cell(r, 1, f"=Gradebook!A{src}").font = Font(name="Arial", size=11, bold=True, color="006600")
        fb.cell(r, 2, f"=Gradebook!X{src}").font = Font(name="Arial", size=14, bold=True, color="006600")
        fb.cell(r, 2).number_format = '0"/75"'
        fb.cell(r, 2).alignment = center
        fb.cell(r, 3, s["theme"]).font = body
        fb.cell(r, 4, s["feedback"]).font = Font(name="Arial", size=10)
        fb.cell(r, 5, f"=Gradebook!Y{src}").font = Font(name="Arial", size=9, color="006600")
        for c in range(1, 6):
            fb.cell(r, c).alignment = wrap_top
            fb.cell(r, c).border = line
        wrapped = len(s["feedback"]) / 85
        breaks = s["feedback"].count("\n")
        fb.row_dimensions[r].height = min(460, max(150, int((wrapped + breaks + 2) * 16)))
        if i % 2 == 0:
            for c in (1, 3):
                fb.cell(r, c).fill = PatternFill("solid", fgColor="FBF7F9")
    fb.column_dimensions["A"].width = 24
    fb.column_dimensions["B"].width = 12
    fb.column_dimensions["C"].width = 36
    fb.column_dimensions["D"].width = 88
    fb.column_dimensions["E"].width = 42
    fb.page_margins.left = 0.5
    fb.page_margins.right = 0.5
    fb.page_margins.top = 0.6
    fb.sheet_view.zoomScale = 110

    # ----- Notes -----
    notes = wb.create_sheet("Notes", 3)
    notes.sheet_properties.tabColor = "B8860B"
    notes.page_setup.orientation = "landscape"
    notes.page_setup.fitToPage = True
    notes.page_setup.fitToWidth = 1
    notes.page_setup.fitToHeight = 1
    notes.page_setup.paperSize = notes.PAPERSIZE_TABLOID
    notes.sheet_view.showGridLines = False
    notes.oddFooter.right.text = "Page &P of &N"
    notes.merge_cells("B2:F2")
    notes["B2"] = "How these scores were decided"
    notes["B2"].font = title_font
    notes["B2"].fill = PatternFill("solid", fgColor="8A6A12")
    notes["B2"].alignment = Alignment(vertical="center", indent=1)
    notes.row_dimensions[2].height = 30

    rules = [
        ("Point values", "Each row is only the Full, Partial, or Missing number on the screenshot. There is no other score. Part totals are SUM formulas. The total is Part 1 + Part 2 + Part 3."),
        ("Full", "The behavior works on a normal purchase, including the edge case when the row is about an edge case. A side crash that a normal purchase never hits is described in the comment and was not deducted. Kaia Hall's empty checkout, and Kristin Martin's and Tedesia McGuffie's unguarded int(payment), are in that group."),
        ("Partial", "The attempt is visible and incomplete or wrong. Examples used here: a cart total that appears only on the final receipt (running subtotal = 2), a zero-change sentence that is not \"No change due.\" (2), coin math that is written in a file that cannot start (4)."),
        ("Missing", "The behavior is not in the program. Saraina Christopher has no coin breakdown. Maya Moore has no coin breakdown. Milaya Phillip never prints the words \"No change due.\""),
        ("Running subtotal", "Full when a dollar total of the whole cart is shown while the customer is still selecting. Partial (2) when the total is kept in a variable, or shown as separate line totals, and the single cart total appears only at checkout. Ashleigh Byles, Kelsey Harpe, Tori Jarrett, Zaleigha Kelley, and Maya Moore are the partials."),
        ("Menu at start", "Full when the opening screen lists the items the machine sells. Gabrielle Rowe's opening screen lists five categories and shows prices only after a category is chosen, so that row is partial (2)."),
        ("\"No change due.\"", "Full when that sentence is what the customer sees if the payment equals the total. Saraina Christopher's \"Change due: $0.00\" and Maya Moore's \"Payment accepted\" are partial (2). Milaya Phillip prints zeros for every coin and no sentence, so the row is missing (0). Her coin rows stay full."),
        ("Tax", "Any clearly applied state rate is full. Rates in this set are 4% Georgia, 5%, 6%, 7% Atlanta, 8%, and 8.9% Atlanta / Fulton. The checked purchase confirmed the tax line."),
        ("Whole dollars", "Full when the prompt asks for whole dollars and a normal integer payment works. A crash on a letter was not deducted when the happy path works. It is named in the comment so it gets fixed before November 22."),
        ("Coins", "Full when the checked purchase returned the right dollars, quarters, dimes, nickels, and pennies. Larger bills ($5, $10, $20) counted as dollars. A one-cent float error would have been partial. None of the running programs had one on the purchase that was checked."),
        ("Does not run", "Amaya Anderson's file raises IndentationError on line 96 and is scored partial on the rows the source attempts. Ashleigh Byles' last line is main()\\ . Her 72 is the score after that backslash is deleted. The Runs column is No for both. If you only award points to a file that runs, set Byles to 0 and leave the comment, which already says that."),
        ("Late", "Nia Scott's file name contains LATE. Score is 75. No penalty is in the total."),
        ("Extra credit", "print_menu, get_item_price, make_change, and amount_due are 5 points each on the final and are not in this 75. The Extra credit column says whether they are present. Raymonet Adeyemi's price function is named item_price. Gabrielle Glass collects payment in get_payment rather than inside amount_due."),
        ("AI disclosure", "Gabrielle Rowe's last line says ChatGPT helped develop, organize, and write portions of the code. The score was not changed because of that sentence. No two files were identical. Shared function names come from the extra-credit list in the assignment."),
        ("What was run", "Each running program got a bad menu entry, two of one item (or the theme's equivalent), a payment below the total, and a payment above it. Separate checks: Adeyemi exact $53 payment, Hall empty checkout, Moore's ignored first selection, Martin and McGuffie typing abc at the payment prompt. Kelsey Harpe's time.sleep was skipped so the run would finish; her file still sleeps about five seconds in a normal demo."),
        ("Not in the zip", "No algorithm worksheets. Do not add the 25-point algorithm section from these files. About 9 of the roughly 32 students did not submit a file in submissions.zip."),
    ]
    notes["B4"] = "Rule"
    notes["C4"] = "How it was applied"
    for c in (2, 3):
        notes.cell(4, c).font = head_font
        notes.cell(4, c).fill = PatternFill("solid", fgColor="8A6A12")
        notes.cell(4, c).alignment = center
    notes.merge_cells("C4:F4")
    for i, (label, text) in enumerate(rules):
        r = 5 + i
        notes.cell(r, 2, label).font = Font(name="Arial", size=10, bold=True, color="6B5208")
        notes.cell(r, 2).alignment = Alignment(wrap_text=True, vertical="top")
        notes.cell(r, 2).fill = PatternFill("solid", fgColor="FBF6E8")
        notes.merge_cells(start_row=r, start_column=3, end_row=r, end_column=6)
        notes.cell(r, 3, text).font = body
        notes.cell(r, 3).alignment = wrap_top
        notes.row_dimensions[r].height = min(96, max(40, int(len(text) / 115 * 18 + 16)))
    notes.column_dimensions["A"].width = 3
    notes.column_dimensions["B"].width = 24
    notes.column_dimensions["C"].width = 36
    notes.column_dimensions["D"].width = 28
    notes.column_dimensions["E"].width = 28
    notes.column_dimensions["F"].width = 28
    notes.row_dimensions[4].height = 18
    notes.freeze_panes = "B5"
    notes.page_setup.fitToHeight = 1
    notes.print_options.horizontalCentered = True
    notes.page_margins.left = 0.5
    notes.page_margins.right = 0.5
    notes.page_margins.top = 0.6

    # rubric key on notes, below the rules, as a small reference table
    start = 5 + len(rules) + 1
    notes.cell(start, 2, "Screenshot point values").font = label_font
    notes.merge_cells(start_row=start, start_column=2, end_row=start, end_column=4)
    head_r = start + 1
    for c, h in enumerate(["Requirement", "Full", "Partial", "Missing"], 2):
        cell = notes.cell(head_r, c, h)
        cell.font = head_font
        cell.fill = PatternFill("solid", fgColor=navy)
        cell.alignment = center
    for i, label in enumerate(LABELS):
        r = head_r + 1 + i
        notes.cell(r, 2, label).font = body
        notes.cell(r, 3, MAX[i]).font = blue
        notes.cell(r, 4, PARTIAL[i]).font = blue
        notes.cell(r, 5, 0).font = blue
        for c in range(2, 6):
            notes.cell(r, c).alignment = center if c > 2 else Alignment(vertical="center")
            notes.cell(r, c).border = line
            notes.cell(r, c).fill = PatternFill("solid", fgColor="F8F5EA" if i % 2 == 0 else white)
        if i in (5, 11):
            notes.row_dimensions[r].height = 18
    notes.cell(head_r + 18, 2, "Part totals on the screenshot are 25, 25, and 25. Blue numbers above are the only legal scores for a row.").font = Font(
        name="Arial", size=8, italic=True, color="666666"
    )
    notes.merge_cells(start_row=head_r + 18, start_column=2, end_row=head_r + 18, end_column=6)

    # print settings for gradebook repeat
    gb.page_setup.fitToHeight = 1
    gb.sheet_properties.pageSetUpPr.fitToPage = True

    path = OUT / "Vending_checkpoint_grades.xlsx"
    wb.save(path)
    return path


def build_markdown():
    check_scores()
    lines = []
    lines.append("# Vending-machine checkpoint")
    lines.append("")
    lines.append("23 programs. Scored on the 75-point code rubric from the screenshot. Comments are written to paste into Canvas.")
    lines.append("")
    lines.append("The 25-point algorithm worksheet was not in the zip, so it is not scored. Extra-credit functions are noted and are not added to the 75. Nia Scott's file is marked late, and no late penalty is in the score. About 9 of the roughly 32 students are not in `submissions.zip`.")
    lines.append("")
    lines.append("The spreadsheet `Vending_checkpoint_grades.xlsx` is the gradebook. Totals there are formulas. This file is the same comments, in reading order.")
    lines.append("")
    lines.append("## For you, before you send it")
    lines.append("")
    lines.append("- Amaya Anderson's file does not compile. Her 38 is partial credit for code that is written and cannot be run. The comment lists the six fixes.")
    lines.append("- Ashleigh Byles' uploaded file does not start, because the last line is `main()\\`. Her 72 is the score once that backslash is deleted. The comment says to treat it as 0 if you only grade a file that runs.")
    lines.append("- Gabrielle Rowe's last line says ChatGPT helped write portions of the code. The score was not changed for that.")
    lines.append("- Files that run were given a bad menu choice, a repeated item, a short payment, and a payment that makes change. The coin count was checked against that change.")
    lines.append("")
    lines.append("## Roster")
    lines.append("")
    lines.append("| Student | Score | Runs | Late |")
    lines.append("|---|---:|---|---|")
    for s in STUDENTS:
        lines.append(f"| {s['name']} | {s['expected']} / 75 | {s['runs']} | {s['late']} |")
    lines.append("")
    total = sum(s["expected"] for s in STUDENTS)
    lines.append(f"Class total of the 23 scores: {total}. Average: {total / 23:.1f}.")
    lines.append("")
    full = [s["name"] for s in STUDENTS if s["expected"] == 75]
    lines.append(f"Full credit: {', '.join(full)}.")
    lines.append("")
    for s in STUDENTS:
        lines.append(f"## {s['name']} — {s['expected']} / 75")
        lines.append("")
        lines.append(f"**{s['theme']}.** File: `{s['file']}`. Runs as submitted: {s['runs']}. Late: {s['late']}.")
        lines.append("")
        lines.append(s["feedback"])
        lines.append("")
        lines.append(f"Extra credit, not in the 75: {s['ec']}.")
        lines.append("")
    path = OUT / "Vending_checkpoint_feedback.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


if __name__ == "__main__":
    xlsx = build_workbook()
    md = build_markdown()
    print(xlsx)
    print(md)
    print("expected total", sum(s["expected"] for s in STUDENTS))
