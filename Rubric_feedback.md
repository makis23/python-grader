# Rubric feedback

Comments are written for the student, and only on rows scored Partial or Missing. A full row has no comment.

Amaya Anderson's uploaded file did not run. Her score here is the repaired file. Ashleigh Byles's trailing backslash is removed in the fixed copy. Nia Scott is already graded at 75/75. Late is not in her score.

## Scores

| Student | Score | Open rows |
|---|---:|---|
| Raymonet Adeyemi | 75 / 75 | None. Every row is full. |
| Amaya Anderson | 72 / 75 | Running subtotal (Partial, 2/5) |
| Chelsey Blanton | 75 / 75 | None. Every row is full. |
| Ashleigh Byles | 72 / 75 | Running subtotal (Partial, 2/5) |
| Saraina Christopher | 58 / 75 | "No change due." message (Partial, 2/4); Correct dollars/coins breakdown (Missing, 0/8); Prints counts with denominations (Missing, 0/7) |
| Nia Givens | 75 / 75 | None. Every row is full. |
| Gabrielle Glass | 75 / 75 | None. Every row is full. |
| Kaia Hall | 75 / 75 | None. Every row is full. |
| Egypt Haricha | 75 / 75 | None. Every row is full. |
| Kelsey Harpe | 72 / 75 | Running subtotal (Partial, 2/5) |
| Tori Jarrett | 72 / 75 | Running subtotal (Partial, 2/5) |
| Mikayla Jones | 75 / 75 | None. Every row is full. |
| Zaleigha Kelley | 72 / 75 | Running subtotal (Partial, 2/5) |
| Kristin Martin | 75 / 75 | None. Every row is full. |
| Tedesia McGuffie | 75 / 75 | None. Every row is full. |
| Alexandra Mereu | 75 / 75 | None. Every row is full. |
| Maya Moore | 44 / 75 | Selections until sentinel (Partial, 2/5); Prints item after each selection (Partial, 2/4); Quantity tracked, shown on receipt (Partial, 2/5); Running subtotal (Partial, 2/5); Insufficient payment handled (Partial, 3/6); "No change due." message (Partial, 2/4); Correct dollars/coins breakdown (Missing, 0/8); Prints counts with denominations (Missing, 0/7) |
| Milaya Phillip | 71 / 75 | "No change due." message (Missing, 0/4) |
| Makaila Pierson | 75 / 75 | None. Every row is full. |
| Gabrielle Rowe | 72 / 75 | Menu printed at start (Partial, 2/5) |
| Nia Scott | 75 / 75 | None. Every row is full. |
| Cara Virgo | 75 / 75 | None. Every row is full. |
| Imani Watson | 75 / 75 | None. Every row is full. |

## Note to Amaya Anderson

Your uploaded file did not run, so none of the vending machine could be demonstrated. The repaired file runs. These are the changes:

1. The body of `amount_due` was not indented, so Python stopped while loading the file.
2. The coin counting sat outside `make_change` and ran before any change existed.
3. The menu used `item[artist]` instead of `item["artist"]`.
4. The selection was saved as `chocice`, and the rest of the program looked for `choice`.
5. The cart update used `cart_quantites`. The cart is named `cart_quantities`.
6. The last line was `if name == "_main_"` instead of `if __name__ == "__main__"`.
7. Checkout and exit were nested inside the cart loop, so choosing 6 or 7 never worked as a menu choice.
8. The receipt printed the payment as "$60.00.00". The extra ".00" is removed.

After those repairs, two copies of Hypnos are $49.98, tax is $4.00, the total is $53.98, and $60 comes back as 6 dollars and 2 pennies. A bad number is rejected, and a short payment is rejected.

The score on the repaired file is 72/75. The open row is Running subtotal: the crate shows each record and how many items are in it, and the dollar subtotal appears only at checkout. Print a dollar subtotal under the crate after each record.

## Note to Ashleigh Byles

The uploaded file ended with `main()\`. That backslash stopped Python before the program started. It is removed in the fixed copy. The score is 72/75. The open row is Running subtotal: print a Total line after every selection. The receipt already shows the quantity.

## Nia Scott

75/75. Every rubric row is full. No comment to paste. Late is not part of this score.

## Partial and missing feedback

### Amaya Anderson — 72 / 75

The uploaded file did not run. Score below is the repaired file in fixed/andersonamaya_CIS_Project_2_FIXED.py. The uploaded file was 38/75 because the behaviors were written and could not be demonstrated.

**Part 2. Running subtotal** — Partial, 2 of 5

After the repair, the crate lists each record with its line price and a count of items. It does not show a running dollar subtotal while the customer is still shopping. The dollar subtotal appears at checkout. Print a subtotal under the crate after each record. That is the only rubric row still open.

### Ashleigh Byles — 72 / 75

The uploaded file ended with main()\ and did not start. That backslash is removed in fixed/bylesashleigh_deliverable_number_2_FIXED.py. The score below is that file.

**Part 2. Running subtotal** — Partial, 2 of 5

After each pick the program prints the item just chosen. The quantity is on the final receipt. The shopper does not see an updated dollar total until checkout. Print a Total line after every selection.

### Saraina Christopher — 58 / 75

**Part 3. "No change due." message** — Partial, 2 of 4

Exact payment prints "Change due: $0.00". The required sentence is "No change due."

**Part 3. Correct dollars/coins breakdown** — Missing, 0 of 8

Change is one number, for example "Change due: $5.32". There is no split into dollars, quarters, dimes, nickels, and pennies. $5.32 is 5 dollars, 1 quarter, 1 nickel, and 2 pennies.

**Part 3. Prints counts with denominations** — Missing, 0 of 7

The receipt never prints a count next to a denomination name. Add lines such as "5 Dollars" and "1 Quarter".

### Kelsey Harpe — 72 / 75

**Part 2. Running subtotal** — Partial, 2 of 5

The dollar total appears on the order screen after the blend is finished. While fragrance notes are still being chosen, print a running dollar subtotal.

### Tori Jarrett — 72 / 75

**Part 2. Running subtotal** — Partial, 2 of 5

Each cart line shows its own total, for example "Lip Gloss x 2 = $10.00". There is no single subtotal of the whole cart before checkout. Add one Total under the cart.

### Zaleigha Kelley — 72 / 75

**Part 2. Running subtotal** — Partial, 2 of 5

After each pick the program prints that perfume and its quantity, then the menu. The rest of the cart and a dollar total appear only on the receipt. Print the whole cart and a Total line after each selection.

### Maya Moore — 44 / 75

**Part 1. Selections until sentinel** — Partial, 2 of 5

The first selection is read and then replaced before it is used. Entering A, then D, then F bought only Flight. Process the selection already read, and read the next one at the bottom of the loop.

**Part 1. Prints item after each selection** — Partial, 2 of 4

The bag line is "(1) @ $75 per day" with no power name. Put the name on that line.

**Part 1. Quantity tracked, shown on receipt** — Partial, 2 of 5

The count is shown, and the item it belongs to is not named. The receipt needs both the quantity and the power.

**Part 2. Running subtotal** — Partial, 2 of 5

The subtotal is kept in a variable and printed only at checkout. Print it on the bag after each power.

**Part 3. Insufficient payment handled** — Partial, 3 of 6

A short payment prints "Your new total is $59.50", and that money is not kept. On a $79.50 total, $20 followed by $80 returned $0.50, so the program still required the original $79.50. Keep the deposit, or tell the customer to enter the full amount again. Do not call the remainder a new total unless the next payment is compared with that remainder.

**Part 3. "No change due." message** — Partial, 2 of 4

Exact payment prints "Payment accepted" rather than "No change due."

**Part 3. Correct dollars/coins breakdown** — Missing, 0 of 8

Change is one dollar amount, for example "Your change is $0.50". There is no split into dollars and coins. $0.50 is 2 quarters.

**Part 3. Prints counts with denominations** — Missing, 0 of 7

The program does not print a count with a denomination name. Add lines such as "2 Quarters".

### Milaya Phillip — 71 / 75

**Part 3. "No change due." message** — Missing, 0 of 4

When the payment matches the total, the program prints Dollars: 0, Quarters: 0, and the rest of the zeros. It never prints "No change due." Add that sentence and skip the zero coin lines.

### Gabrielle Rowe — 72 / 75

**Part 1. Menu printed at start** — Partial, 2 of 5

The opening screen lists Height, Personality, Appearance, Relationship Traits, and Lifestyle, with no prices. The traits and prices appear only after a category is chosen. Print the items and their prices on the opening menu.

## Students with every row full

- Raymonet Adeyemi: 75/75. No partial or missing feedback.
- Chelsey Blanton: 75/75. No partial or missing feedback.
- Nia Givens: 75/75. No partial or missing feedback.
- Gabrielle Glass: 75/75. No partial or missing feedback.
- Kaia Hall: 75/75. No partial or missing feedback.
- Egypt Haricha: 75/75. No partial or missing feedback.
- Mikayla Jones: 75/75. No partial or missing feedback.
- Kristin Martin: 75/75. No partial or missing feedback.
- Tedesia McGuffie: 75/75. No partial or missing feedback.
- Alexandra Mereu: 75/75. No partial or missing feedback.
- Makaila Pierson: 75/75. No partial or missing feedback.
- Nia Scott: 75/75. No partial or missing feedback.
- Cara Virgo: 75/75. No partial or missing feedback.
- Imani Watson: 75/75. No partial or missing feedback.
