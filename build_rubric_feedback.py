# -*- coding: utf-8 -*-
"""Rubric-row feedback. Comments only where the score is partial or missing."""
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from pathlib import Path

OUT = Path(r"C:\Users\User\Documents\python-grader")

ROWS = [
    ("Part 1", "Menu printed at start", 5, 2),
    ("Part 1", "Custom items", 3, 1),
    ("Part 1", "At least 5 items", 3, 1),
    ("Part 1", "Selections until sentinel", 5, 2),
    ("Part 1", "Prints item after each selection", 4, 2),
    ("Part 1", "Quantity tracked, shown on receipt", 5, 2),
    ("Part 2", "Running subtotal", 5, 2),
    ("Part 2", "Checkout sentinel in menu", 3, 1),
    ("Part 2", "Input validation", 5, 2),
    ("Part 2", "Subtotal + sales tax", 5, 2),
    ("Part 2", "Whole-dollar payment", 4, 2),
    ("Part 2", "Change due calculated", 3, 1),
    ("Part 3", "Insufficient payment handled", 6, 3),
    ("Part 3", '"No change due." message', 4, 2),
    ("Part 3", "Correct dollars/coins breakdown", 8, 4),
    ("Part 3", "Prints counts with denominations", 7, 3),
]

def full_scores():
    return [r[2] for r in ROWS]

# Index of running subtotal is 6.
def with_subtotal_partial():
    s = full_scores()
    s[6] = 2
    return s

STUDENTS = [
    {
        "name": "Raymonet Adeyemi",
        "scores": full_scores(),
        "note": "",
        "gaps": {},
    },
    {
        "name": "Amaya Anderson",
        "scores": with_subtotal_partial(),
        "note": (
            "The uploaded file did not run. Score below is the repaired file in "
            "fixed/andersonamaya_CIS_Project_2_FIXED.py. The uploaded file was 38/75 "
            "because the behaviors were written and could not be demonstrated."
        ),
        "gaps": {
            "Running subtotal": (
                "After the repair, the crate lists each record with its line price and a count of "
                "items. It does not show a running dollar subtotal while the customer is still "
                "shopping. The dollar subtotal appears at checkout. Print a subtotal under the "
                "crate after each record. That is the only rubric row still open."
            ),
        },
    },
    {
        "name": "Chelsey Blanton",
        "scores": full_scores(),
        "note": "",
        "gaps": {},
    },
    {
        "name": "Ashleigh Byles",
        "scores": with_subtotal_partial(),
        "note": (
            "The uploaded file ended with main()\\ and did not start. That backslash is removed "
            "in fixed/bylesashleigh_deliverable_number_2_FIXED.py. The score below is that file."
        ),
        "gaps": {
            "Running subtotal": (
                "After each pick the program prints the item just chosen. The quantity is on the "
                "final receipt. The shopper does not see an updated dollar total until checkout. "
                "Print a Total line after every selection."
            ),
        },
    },
    {
        "name": "Saraina Christopher",
        "scores": [5, 3, 3, 5, 4, 5, 5, 3, 5, 5, 4, 3, 6, 2, 0, 0],
        "note": "",
        "gaps": {
            '"No change due." message': (
                "Exact payment prints \"Change due: $0.00\". The required sentence is \"No change due.\""
            ),
            "Correct dollars/coins breakdown": (
                "Change is one number, for example \"Change due: $5.32\". There is no split into "
                "dollars, quarters, dimes, nickels, and pennies. $5.32 is 5 dollars, 1 quarter, "
                "1 nickel, and 2 pennies."
            ),
            "Prints counts with denominations": (
                "The receipt never prints a count next to a denomination name. Add lines such as "
                "\"5 Dollars\" and \"1 Quarter\"."
            ),
        },
    },
    {
        "name": "Nia Givens",
        "scores": full_scores(),
        "note": "",
        "gaps": {},
    },
    {
        "name": "Gabrielle Glass",
        "scores": full_scores(),
        "note": "",
        "gaps": {},
    },
    {
        "name": "Kaia Hall",
        "scores": full_scores(),
        "note": "",
        "gaps": {},
    },
    {
        "name": "Egypt Haricha",
        "scores": full_scores(),
        "note": "",
        "gaps": {},
    },
    {
        "name": "Kelsey Harpe",
        "scores": with_subtotal_partial(),
        "note": "",
        "gaps": {
            "Running subtotal": (
                "The dollar total appears on the order screen after the blend is finished. "
                "While fragrance notes are still being chosen, print a running dollar subtotal."
            ),
        },
    },
    {
        "name": "Tori Jarrett",
        "scores": with_subtotal_partial(),
        "note": "",
        "gaps": {
            "Running subtotal": (
                "Each cart line shows its own total, for example \"Lip Gloss x 2 = $10.00\". "
                "There is no single subtotal of the whole cart before checkout. Add one Total "
                "under the cart."
            ),
        },
    },
    {
        "name": "Mikayla Jones",
        "scores": full_scores(),
        "note": "",
        "gaps": {},
    },
    {
        "name": "Zaleigha Kelley",
        "scores": with_subtotal_partial(),
        "note": "",
        "gaps": {
            "Running subtotal": (
                "After each pick the program prints that perfume and its quantity, then the menu. "
                "The rest of the cart and a dollar total appear only on the receipt. Print the "
                "whole cart and a Total line after each selection."
            ),
        },
    },
    {
        "name": "Kristin Martin",
        "scores": full_scores(),
        "note": "",
        "gaps": {},
    },
    {
        "name": "Tedesia McGuffie",
        "scores": full_scores(),
        "note": "",
        "gaps": {},
    },
    {
        "name": "Alexandra Mereu",
        "scores": full_scores(),
        "note": "",
        "gaps": {},
    },
    {
        "name": "Maya Moore",
        "scores": [5, 3, 3, 2, 2, 2, 2, 3, 5, 5, 4, 3, 3, 2, 0, 0],
        "note": "",
        "gaps": {
            "Selections until sentinel": (
                "The first selection is read and then replaced before it is used. Entering A, "
                "then D, then F bought only Flight. Process the selection already read, and read "
                "the next one at the bottom of the loop."
            ),
            "Prints item after each selection": (
                "The bag line is \"(1) @ $75 per day\" with no power name. Put the name on that line."
            ),
            "Quantity tracked, shown on receipt": (
                "The count is shown, and the item it belongs to is not named. The receipt needs "
                "both the quantity and the power."
            ),
            "Running subtotal": (
                "The subtotal is kept in a variable and printed only at checkout. Print it on the "
                "bag after each power."
            ),
            "Insufficient payment handled": (
                "A short payment prints \"Your new total is $59.50\", and that money is not kept. "
                "On a $79.50 total, $20 followed by $80 returned $0.50, so the program still "
                "required the original $79.50. Keep the deposit, or tell the customer to enter "
                "the full amount again. Do not call the remainder a new total unless the next "
                "payment is compared with that remainder."
            ),
            '"No change due." message': (
                "Exact payment prints \"Payment accepted\" rather than \"No change due.\""
            ),
            "Correct dollars/coins breakdown": (
                "Change is one dollar amount, for example \"Your change is $0.50\". There is no "
                "split into dollars and coins. $0.50 is 2 quarters."
            ),
            "Prints counts with denominations": (
                "The program does not print a count with a denomination name. Add lines such as "
                "\"2 Quarters\"."
            ),
        },
    },
    {
        "name": "Milaya Phillip",
        "scores": [5, 3, 3, 5, 4, 5, 5, 3, 5, 5, 4, 3, 6, 0, 8, 7],
        "note": "",
        "gaps": {
            '"No change due." message': (
                "When the payment matches the total, the program prints Dollars: 0, Quarters: 0, "
                "and the rest of the zeros. It never prints \"No change due.\" Add that sentence "
                "and skip the zero coin lines."
            ),
        },
    },
    {
        "name": "Makaila Pierson",
        "scores": full_scores(),
        "note": "",
        "gaps": {},
    },
    {
        "name": "Gabrielle Rowe",
        "scores": [2, 3, 3, 5, 4, 5, 5, 3, 5, 5, 4, 3, 6, 4, 8, 7],
        "note": "",
        "gaps": {
            "Menu printed at start": (
                "The opening screen lists Height, Personality, Appearance, Relationship Traits, "
                "and Lifestyle, with no prices. The traits and prices appear only after a category "
                "is chosen. Print the items and their prices on the opening menu."
            ),
        },
    },
    {
        "name": "Nia Scott",
        "scores": full_scores(),
        "note": "Grading is complete. The filename is marked LATE. No late penalty is in this score.",
        "gaps": {},
    },
    {
        "name": "Cara Virgo",
        "scores": full_scores(),
        "note": "",
        "gaps": {},
    },
    {
        "name": "Imani Watson",
        "scores": full_scores(),
        "note": "",
        "gaps": {},
    },
]


def status_for(awarded, full, partial):
    if awarded == full:
        return "Full"
    if awarded == 0:
        return "Missing"
    if awarded == partial:
        return "Partial"
    raise ValueError((awarded, full, partial))


def check():
    assert len(STUDENTS) == 23
    for s in STUDENTS:
        assert len(s["scores"]) == 16
        for i, awarded in enumerate(s["scores"]):
            part, name, full, partial = ROWS[i]
            status = status_for(awarded, full, partial)
            if status == "Full":
                assert name not in s["gaps"], (s["name"], name)
            else:
                assert name in s["gaps"] and s["gaps"][name], (s["name"], name)
        s["total"] = sum(s["scores"])


def build_xlsx():
    check()
    wb = Workbook()
    navy = "1F4E79"
    teal = "0F6E6E"
    wine = "7B2D4B"
    pale = "E7EEF5"
    yellow = "FFF2CC"
    red = "FCE4EC"
    green = "E2EFDA"
    white = "FFFFFF"
    thin = Border(
        left=Side(style="thin", color="D0D7E2"),
        right=Side(style="thin", color="D0D7E2"),
        top=Side(style="thin", color="D0D7E2"),
        bottom=Side(style="thin", color="D0D7E2"),
    )
    title = Font(name="Arial", size=16, bold=True, color=white)
    head = Font(name="Arial", size=9, bold=True, color=white)
    body = Font(name="Arial", size=10)
    bold = Font(name="Arial", size=10, bold=True)
    blue = Font(name="Arial", size=10, color="0000FF")
    wrap = Alignment(wrap_text=True, vertical="top")
    center = Alignment(wrap_text=True, vertical="center", horizontal="center")

    cover = wb.active
    cover.title = "For the client"
    cover.sheet_properties.tabColor = navy
    cover.sheet_view.showGridLines = False
    cover.merge_cells("B2:F2")
    cover["B2"] = "Rubric feedback  ·  partial and missing rows only"
    cover["B2"].font = title
    cover["B2"].fill = PatternFill("solid", fgColor=navy)
    cover["B2"].alignment = Alignment(vertical="center", indent=1)
    cover.row_dimensions[2].height = 32
    cover.merge_cells("B3:F3")
    cover["B3"] = "Full rows are listed on All rubric rows and have no comment. Feedback text is only where the score is Partial or Missing."
    cover["B3"].font = Font(name="Arial", size=10, italic=True)
    cover.row_dimensions[3].height = 20

    blocks = [
        ("Amaya Anderson",
         "Her uploaded file did not run. The repaired file is fixed/andersonamaya_CIS_Project_2_FIXED.py. "
         "It now completes a purchase: two copies of Hypnos are $49.98, tax $4.00, total $53.98, and $60 comes back as 6 dollars and 2 pennies. "
         "The note at the top of that file is the note for her. After the repair she is 72/75. The only open rubric row is Running subtotal."),
        ("Ashleigh Byles",
         "The trailing backslash on main()\\ is removed in fixed/bylesashleigh_deliverable_number_2_FIXED.py. Her score stays 72/75. The only open rubric row is Running subtotal."),
        ("Nia Scott",
         "Grading was already complete. She is 75/75. Every rubric row is full. Late is not part of the score and there is no late comment to paste."),
    ]
    r = 5
    for label, text in blocks:
        cover.cell(r, 2, label).font = Font(name="Arial", size=12, bold=True, color=navy)
        cover.merge_cells(start_row=r + 1, start_column=2, end_row=r + 1, end_column=6)
        cover.cell(r + 1, 2, text).font = body
        cover.cell(r + 1, 2).alignment = wrap
        cover.row_dimensions[r + 1].height = 62
        r += 3
    cover.column_dimensions["A"].width = 3
    cover.column_dimensions["B"].width = 28
    for col in "CDEF":
        cover.column_dimensions[col].width = 24

    gaps = wb.create_sheet("Partial and missing", 1)
    gaps.sheet_properties.tabColor = wine
    gaps.page_setup.orientation = "landscape"
    gaps.page_setup.fitToPage = True
    gaps.page_setup.fitToWidth = 1
    gaps.page_setup.fitToHeight = 1
    gaps.page_setup.paperSize = gaps.PAPERSIZE_TABLOID
    gaps.freeze_panes = "A5"
    gaps.auto_filter.ref = "A4:H4"
    gaps.merge_cells("A1:H1")
    gaps["A1"] = "Feedback for Partial and Missing rows"
    gaps["A1"].font = title
    gaps["A1"].fill = PatternFill("solid", fgColor=wine)
    gaps["A1"].alignment = Alignment(vertical="center", indent=1)
    gaps.row_dimensions[1].height = 28
    gaps.merge_cells("A2:H2")
    gaps["A2"] = "Paste the Feedback cell to the student for that requirement. Students with every row full are on the next sheet and are not repeated here."
    gaps["A2"].font = Font(name="Arial", size=9, italic=True)
    gaps.row_dimensions[2].height = 18
    headers = ["Student", "Total /75", "Part", "Requirement", "Awarded", "Full marks", "Status", "Feedback to the student"]
    for c, h in enumerate(headers, 1):
        cell = gaps.cell(4, c, h)
        cell.font = head
        cell.fill = PatternFill("solid", fgColor=wine)
        cell.alignment = center
    gaps.row_dimensions[4].height = 22

    excel_row = 5
    for s in STUDENTS:
        for i, awarded in enumerate(s["scores"]):
            part, name, full, partial = ROWS[i]
            status = status_for(awarded, full, partial)
            if status == "Full":
                continue
            gaps.cell(excel_row, 1, s["name"]).font = bold
            gaps.cell(excel_row, 2, f"=SUMIF('All rubric rows'!A:A,A{excel_row},'All rubric rows'!E:E)").font = Font(name="Arial", size=10, bold=True, color="006600")
            gaps.cell(excel_row, 2).alignment = center
            gaps.cell(excel_row, 3, part).font = body
            gaps.cell(excel_row, 4, name).font = body
            gaps.cell(excel_row, 5, awarded).font = blue
            gaps.cell(excel_row, 5).alignment = center
            gaps.cell(excel_row, 6, full).font = body
            gaps.cell(excel_row, 6).alignment = center
            gaps.cell(excel_row, 7, status).font = bold
            gaps.cell(excel_row, 8, s["gaps"][name]).font = body
            fill = yellow if status == "Partial" else red
            for c in range(1, 9):
                gaps.cell(excel_row, c).alignment = wrap if c in (4, 8) else center
                gaps.cell(excel_row, c).border = thin
                if c in (1, 4, 7, 8):
                    gaps.cell(excel_row, c).fill = PatternFill("solid", fgColor=fill)
            gaps.cell(excel_row, 1).alignment = Alignment(wrap_text=True, vertical="center")
            gaps.row_dimensions[excel_row].height = 64
            excel_row += 1
    last_gap = excel_row - 1
    gaps.auto_filter.ref = f"A4:H{last_gap}"
    widths = {"A": 24, "B": 12, "C": 12, "D": 36, "E": 12, "F": 14, "G": 12, "H": 88}
    for col, w in widths.items():
        gaps.column_dimensions[col].width = w
    gaps.page_setup.fitToHeight = 1
    gaps.oddFooter.right.text = "Page &P of &N"
    gaps.print_title_rows = "1:4"

    allrows = wb.create_sheet("All rubric rows", 2)
    allrows.sheet_properties.tabColor = teal
    allrows.page_setup.orientation = "landscape"
    allrows.page_setup.fitToPage = True
    allrows.page_setup.fitToWidth = 1
    allrows.page_setup.fitToHeight = 0
    allrows.page_setup.paperSize = allrows.PAPERSIZE_TABLOID
    allrows.freeze_panes = "A5"
    allrows.merge_cells("A1:H1")
    allrows["A1"] = "Every rubric row for every student"
    allrows["A1"].font = title
    allrows["A1"].fill = PatternFill("solid", fgColor=teal)
    allrows["A1"].alignment = Alignment(vertical="center", indent=1)
    allrows.row_dimensions[1].height = 28
    allrows.merge_cells("A2:H2")
    allrows["A2"] = "Awarded points are entered in blue. Full rows have a blank feedback cell. Filter Status to Partial or Missing to match the other sheet."
    allrows["A2"].font = Font(name="Arial", size=9, italic=True)
    for c, h in enumerate(headers, 1):
        cell = allrows.cell(4, c, h)
        cell.font = head
        cell.fill = PatternFill("solid", fgColor=teal)
        cell.alignment = center
    rr = 5
    for s in STUDENTS:
        block_start = rr
        for i, awarded in enumerate(s["scores"]):
            part, name, full, partial = ROWS[i]
            status = status_for(awarded, full, partial)
            allrows.cell(rr, 1, s["name"]).font = bold
            allrows.cell(rr, 2, f"=SUM($E{block_start}:$E{block_start + 15})").font = Font(name="Arial", size=10, bold=True, color="006600")
            allrows.cell(rr, 3, part).font = body
            allrows.cell(rr, 4, name).font = body
            allrows.cell(rr, 5, awarded).font = blue
            allrows.cell(rr, 6, full).font = body
            allrows.cell(rr, 7, status).font = bold
            feedback = s["gaps"].get(name, "")
            allrows.cell(rr, 8, feedback).font = body
            if status == "Full":
                fill = green
            elif status == "Partial":
                fill = yellow
            else:
                fill = red
            for c in range(1, 9):
                allrows.cell(rr, c).alignment = center
                allrows.cell(rr, c).border = thin
                allrows.cell(rr, c).fill = PatternFill("solid", fgColor=fill if c == 7 else white)
            allrows.cell(rr, 4).alignment = Alignment(vertical="center", wrap_text=True)
            allrows.cell(rr, 8).alignment = wrap
            allrows.row_dimensions[rr].height = 18 if status == "Full" else 48
            rr += 1
    allrows.auto_filter.ref = f"A4:H{rr - 1}"
    for col, w in widths.items():
        allrows.column_dimensions[col].width = w
    allrows.print_title_rows = "1:4"
    allrows.page_setup.fitToHeight = False
    allrows.oddFooter.right.text = "Page &P of &N"

    path = OUT / "Rubric_feedback.xlsx"
    wb.save(path)
    return path


def build_md():
    check()
    lines = []
    lines.append("# Rubric feedback")
    lines.append("")
    lines.append("Comments are written for the student, and only on rows scored Partial or Missing. A full row has no comment.")
    lines.append("")
    lines.append("Amaya Anderson's uploaded file did not run. Her score here is the repaired file. Ashleigh Byles's trailing backslash is removed in the fixed copy. Nia Scott is already graded at 75/75. Late is not in her score.")
    lines.append("")
    lines.append("## Scores")
    lines.append("")
    lines.append("| Student | Score | Open rows |")
    lines.append("|---|---:|---|")
    for s in STUDENTS:
        open_rows = []
        for i, awarded in enumerate(s["scores"]):
            part, name, full, partial = ROWS[i]
            status = status_for(awarded, full, partial)
            if status != "Full":
                open_rows.append(f"{name} ({status}, {awarded}/{full})")
        shown = "; ".join(open_rows) if open_rows else "None. Every row is full."
        lines.append(f"| {s['name']} | {s['total']} / 75 | {shown} |")
    lines.append("")
    lines.append("## Note to Amaya Anderson")
    lines.append("")
    lines.append("Your uploaded file did not run, so none of the vending machine could be demonstrated. The repaired file runs. These are the changes:")
    lines.append("")
    lines.append("1. The body of `amount_due` was not indented, so Python stopped while loading the file.")
    lines.append("2. The coin counting sat outside `make_change` and ran before any change existed.")
    lines.append("3. The menu used `item[artist]` instead of `item[\"artist\"]`.")
    lines.append("4. The selection was saved as `chocice`, and the rest of the program looked for `choice`.")
    lines.append("5. The cart update used `cart_quantites`. The cart is named `cart_quantities`.")
    lines.append("6. The last line was `if name == \"_main_\"` instead of `if __name__ == \"__main__\"`.")
    lines.append("7. Checkout and exit were nested inside the cart loop, so choosing 6 or 7 never worked as a menu choice.")
    lines.append("")
    lines.append("After those repairs, two copies of Hypnos are $49.98, tax is $4.00, the total is $53.98, and $60 comes back as 6 dollars and 2 pennies. A bad number is rejected, and a short payment is rejected.")
    lines.append("")
    lines.append("The score on the repaired file is 72/75. The open row is Running subtotal: the crate shows each record and how many items are in it, and the dollar subtotal appears only at checkout. Print a dollar subtotal under the crate after each record.")
    lines.append("")
    lines.append("## Note to Ashleigh Byles")
    lines.append("")
    lines.append("The uploaded file ended with `main()\\`. That backslash stopped Python before the program started. It is removed in the fixed copy. The score is 72/75. The open row is Running subtotal: print a Total line after every selection. The receipt already shows the quantity.")
    lines.append("")
    lines.append("## Nia Scott")
    lines.append("")
    lines.append("75/75. Every rubric row is full. No comment to paste. Late is not part of this score.")
    lines.append("")
    lines.append("## Partial and missing feedback")
    lines.append("")
    for s in STUDENTS:
        gap_items = []
        for i, awarded in enumerate(s["scores"]):
            part, name, full, partial = ROWS[i]
            status = status_for(awarded, full, partial)
            if status != "Full":
                gap_items.append((part, name, awarded, full, status, s["gaps"][name]))
        if not gap_items:
            continue
        lines.append(f"### {s['name']} — {s['total']} / 75")
        lines.append("")
        if s["note"]:
            lines.append(s["note"])
            lines.append("")
        for part, name, awarded, full, status, text in gap_items:
            lines.append(f"**{part}. {name}** — {status}, {awarded} of {full}")
            lines.append("")
            lines.append(text)
            lines.append("")
    lines.append("## Students with every row full")
    lines.append("")
    full_names = [s["name"] for s in STUDENTS if not s["gaps"]]
    for name in full_names:
        score = next(s["total"] for s in STUDENTS if s["name"] == name)
        lines.append(f"- {name}: {score}/75. No partial or missing feedback.")
    lines.append("")
    path = OUT / "Rubric_feedback.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


if __name__ == "__main__":
    print(build_xlsx())
    print(build_md())
    check()
    print("students", len(STUDENTS), "total", sum(s["total"] for s in STUDENTS))
