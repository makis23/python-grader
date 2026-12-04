"""Final-project gradebook. Code uses the screenshot rubric. Algorithm is separate."""

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

OUT = r"C:\Users\User\Documents\python-grader\Final_grades.xlsx"

# last, first, late, runs, code, algorithm, comment
# Pierson arrived after the zip. Same program as the checkpoint. No algorithm.
ROWS = [
    ("Adeyemi", "Raymonet", "No", "Yes", 75, 25, ""),
    ("Anderson", "Amaya", "No", "Yes", 72, 15,
     "Running subtotal is Partial (2/5): the crate lists each record and an item count, and the dollar subtotal appears only at checkout. "
     "Algorithm is 15/25: the worksheet is filled in, but it describes random prices and a test purchase of Ctrl and Hypnos. The program uses fixed prices, and item 1 is Hypnos."),
    ("Blanton", "Chelsey", "No", "Yes", 75, 0, ""),
    ("Byles", "Ashleigh", "No", "Yes", 75, 0, ""),
    ("Christopher", "Saraina", "No", "Yes", 75, 0, ""),
    ("Felix", "Ashley", "No", "Yes", 72, 0,
     "Insufficient payment is Partial (3/6): on an $89.96 total, $10 printed \"The remaining balance is $79.96. Pay the remaining.\" "
     "The $10 was not kept. $100 was compared with $89.96 and the change was $10.04. Keep the deposit, or ask for the full amount again."),
    ("Givens", "Nia", "No", "Yes", 75, 0, ""),
    ("Glass", "Gabrielle", "No", "Yes", 75, 0, "Notebook and .py are the same program. Graded once."),
    ("Hall", "Kaia", "No", "Yes", 75, 0, ""),
    ("Haricha", "Egypt", "No", "Yes", 75, 25, ""),
    ("Harpe", "Kelsey", "No", "Yes", 75, 25, ""),
    ("Jarrett", "Tori", "No", "Yes", 72, 0,
     "Running subtotal is Partial (2/5): each cart line has its own total, for example \"Lip Gloss x 2 = $10.00\". There is no single subtotal of the whole cart before checkout."),
    ("Jones", "Mikayla", "No", "No", 75, 15,
     "The file does not start. Lines 3-16 are an algorithm pasted into the code cell, and a curly quote on line 15 stops Python. "
     "The program under those lines is complete, so the code score is 75. If you only count a file that runs, set the code score to 0 until those lines are commented out or moved. "
     "Algorithm is 15/25: the steps cover the bookstore, and there is no separate input, output, or test-data section."),
    ("Kelley", "Zaleigha", "No", "Yes", 75, 0, ""),
    ("Martin", "Kristin", "No", "Yes", 75, 25, "Algorithm is in the notebook, not a separate worksheet. It matches the program."),
    ("McGuffie", "Tedesia", "No", "Yes", 75, 0, ""),
    ("Mereu", "Alexandra", "Yes", "Yes", 75, 0, "Filename is marked LATE. No late penalty."),
    ("Moore", "Maya", "Yes", "Yes", 44, 0,
     "Filename is marked LATE. No late penalty. The program is unchanged from the checkpoint. "
     "Selections until sentinel Partial (2/5): the first selection is discarded. A, then D, then F bought only Flight. "
     "Prints item after selection Partial (2/4) and quantity on receipt Partial (2/5): the bag line is \"(1) @ $75 per day\" with no power name. "
     "Running subtotal Partial (2/5): the dollar total is printed only at checkout. "
     "Insufficient payment Partial (3/6): \"Your new total\" is not what the next payment is compared with. On $79.50, $20 then $80 returned $0.50. "
     "\"No change due.\" Partial (2/4): exact payment prints \"Payment accepted\". "
     "Coins Missing (0/8) and denomination counts Missing (0/7): change is one dollar amount."),
    ("Phillip", "Milaya", "No", "Yes", 75, 0, ""),
    ("Pierson", "Makaila", "No", "Yes", 75, 0,
     "Arrived after the zip. Same program as the checkpoint. No algorithm in the notebook."),
    ("Robinson", "Skylar", "No", "Yes", 75, 0, ""),
    ("Rowe", "Gabrielle", "Yes", "Yes", 75, 0, "Filename is marked LATE. No late penalty."),
    ("Scott", "Nia", "No", "Yes", 75, 0, ""),
    ("Virgo", "Cara", "No", "Yes", 75, 0, ""),
    ("Watson", "Imani", "No", "Yes", 75, 25, ""),
]


def main():
    wb = Workbook()
    scores = wb.active
    scores.title = "Scores"
    notes = wb.create_sheet("Notes")

    navy = "1F4E79"
    header_fill = PatternFill("solid", fgColor=navy)
    header_font = Font(name="Arial", size=10, bold=True, color="FFFFFF")
    body = Font(name="Arial", size=10)
    blue = Font(name="Arial", size=10, color="0000FF")
    green = Font(name="Arial", size=10, color="008000")
    wrap = Alignment(wrap_text=True, vertical="top")
    thin = Border(
        left=Side(style="thin", color="D9D9D9"),
        right=Side(style="thin", color="D9D9D9"),
        top=Side(style="thin", color="D9D9D9"),
        bottom=Side(style="thin", color="D9D9D9"),
    )

    scores["A1"] = "Final project — vending machine"
    scores["A1"].font = Font(name="Arial", size=16, bold=True, color=navy)
    scores["A2"] = (
        "Code is the 75-point screenshot rubric. Algorithm is 25 and is scored only when a worksheet or writeup was uploaded. "
        "Total = code + algorithm. Extra credit is not included. Late is flagged and not deducted. "
        "A comment is filled in only when a code row is Partial or Missing, or when the algorithm or the file itself needs a note."
    )
    scores["A2"].font = Font(name="Arial", size=9, italic=True, color="595959")
    scores["A2"].alignment = wrap
    scores.row_dimensions[2].height = 36
    scores.merge_cells("A2:H2")

    headers = ["Student", "Late", "Runs", "Code /75", "Algorithm /25", "Total /100", "Checkpoint code", "Comment"]
    for col, text in enumerate(headers, 1):
        cell = scores.cell(4, col, text)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(wrap_text=True, vertical="center")

    # Checkpoint code for the comparison column. Felix and Robinson have no prior score.
    prior = {
        "Adeyemi": 75, "Anderson": 38, "Blanton": 75, "Byles": 72, "Christopher": 58,
        "Givens": 75, "Glass": 75, "Hall": 75, "Haricha": 75, "Harpe": 72,
        "Jarrett": 72, "Jones": 75, "Kelley": 72, "Martin": 75, "McGuffie": 75,
        "Mereu": 75, "Moore": 44, "Phillip": 71, "Pierson": 75, "Rowe": 72,
        "Scott": 75, "Virgo": 75, "Watson": 75,
    }

    first = 5
    for i, row in enumerate(ROWS):
        last, first_name, late, runs, code, algorithm, comment = row
        r = first + i
        scores.cell(r, 1, f"{last}, {first_name}").font = body
        scores.cell(r, 2, late).font = body
        scores.cell(r, 3, runs).font = body
        code_cell = scores.cell(r, 4, code if code is not None else "—")
        alg_cell = scores.cell(r, 5, algorithm if algorithm is not None else "—")
        code_cell.font = blue
        alg_cell.font = blue
        total = scores.cell(r, 6)
        if code is None:
            total.value = "—"
            total.font = body
        else:
            total.value = f"=D{r}+E{r}"
            total.font = green
        prior_score = prior.get(last)
        scores.cell(r, 7, prior_score if prior_score is not None else "—").font = body
        comment_cell = scores.cell(r, 8, comment)
        comment_cell.font = body
        comment_cell.alignment = wrap
        for col in range(1, 9):
            scores.cell(r, col).border = thin
            scores.cell(r, col).alignment = wrap
        scores.row_dimensions[r].height = 48 if comment else 18

    last_row = first + len(ROWS) - 1
    summary = last_row + 2
    scores.cell(summary, 1, "Students with a final file").font = Font(name="Arial", size=10, bold=True)
    scores.cell(summary, 4, f'=COUNT(D{first}:D{last_row})').font = green
    scores.cell(summary + 1, 1, "Average code").font = body
    scores.cell(summary + 1, 4, f'=ROUND(AVERAGE(D{first}:D{last_row}),1)').font = green
    scores.cell(summary + 2, 1, "Average total").font = body
    scores.cell(summary + 2, 4, f'=ROUND(AVERAGE(F{first}:F{last_row}),1)').font = green
    scores.cell(summary + 3, 1, "Files that do not run").font = body
    scores.cell(summary + 3, 4, f'=COUNTIF(C{first}:C{last_row},"No")').font = green

    widths = [24, 10, 10, 14, 16, 14, 18, 88]
    for i, width in enumerate(widths, 1):
        scores.column_dimensions[get_column_letter(i)].width = width
    scores.auto_filter.ref = f"A4:H{last_row}"
    scores.freeze_panes = "A5"
    scores.page_setup.orientation = "landscape"
    scores.page_setup.fitToPage = True
    scores.page_setup.fitToWidth = 1
    scores.page_setup.fitToHeight = 1
    scores.sheet_properties.pageSetUpPr.fitToPage = True
    scores.page_setup.paperSize = scores.PAPERSIZE_TABLOID
    scores.print_title_rows = "1:4"
    scores.page_setup.horizontalCentered = True
    scores.sheet_view.showGridLines = False
    scores.oddHeader.left.text = "Final project grades"
    scores.oddFooter.right.text = "Page &P of &N"

    notes["A1"] = "How these scores were set"
    notes["A1"].font = Font(name="Arial", size=14, bold=True, color=navy)
    note_lines = [
        "Code /75 uses the same rows as the checkpoint screenshot. Full, Partial, and Missing stay at those point values. A comment is written only for a Partial or Missing row.",
        "Full means the behavior works on a normal purchase. A side crash that a normal purchase never hits is not deducted.",
        "Running subtotal is Full only when a whole-cart dollar total is shown while the customer is still selecting. Separate line totals, or a total that appears only at checkout, are Partial (2).",
        "\"No change due.\" has to be that sentence. Different wording is Partial (2). A list of zeros with no sentence is Missing (0).",
        "Coins are Full when a checked purchase returns the right dollars, quarters, dimes, nickels, and pennies.",
        "Algorithm /25: 25 when the writeup covers input, process, and output and matches the program. 15 when it is present but thin or contradicts the code. 0 when nothing was uploaded. This scale was not on the screenshot. Change any of these if you scored the worksheets yourself.",
        "Students with an algorithm file or writeup: Adeyemi, Anderson, Haricha, Harpe, Jones, Martin, Watson. Martin’s is in the notebook. Jones’s is pasted at the top of the code cell.",
        "Extra-credit function names are not added to the total.",
        "Late filenames this round: Alexandra Mereu, Maya Moore, Gabrielle Rowe. No penalty, same as Nia Scott on the checkpoint. Scott’s final filename is not marked late.",
        "Makaila Pierson arrived after the zip, in deliverable2 (2).ipynb. It is the same program as her checkpoint: code 75, no algorithm, total 75. No partial or missing rows.",
        "Gabrielle Glass uploaded a notebook and a .py of the same program. One score.",
        "Mikayla Jones does not run. The code score is the program under the un-commented algorithm. Set it to 0 if a file must run.",
        "Ashley Felix is new. A short payment is not kept, so insufficient payment is Partial. Skylar Robinson is new and complete.",
        "Unchanged from the checkpoint: Nia Givens 75, Tori Jarrett 72, Alexandra Mereu 75, Maya Moore 44.",
        "Code moved up: Amaya Anderson 38 to 72 (the file now runs), Ashleigh Byles 72 to 75 (the file now starts and shows a running subtotal), Saraina Christopher 58 to 75, Kelsey Harpe 72 to 75, Zaleigha Kelley 72 to 75, Milaya Phillip 71 to 75, Gabrielle Rowe 72 to 75.",
    ]
    for i, line in enumerate(note_lines, 3):
        notes.cell(i, 1, line).font = body
        notes.cell(i, 1).alignment = wrap
        notes.row_dimensions[i].height = 32
    notes.column_dimensions["A"].width = 120
    notes.page_setup.fitToPage = True
    notes.page_setup.fitToWidth = 1
    notes.page_setup.fitToHeight = 1
    notes.sheet_properties.pageSetUpPr.fitToPage = True
    notes.page_setup.orientation = "landscape"
    notes.page_setup.paperSize = notes.PAPERSIZE_TABLOID
    notes.sheet_view.showGridLines = False

    wb.save(OUT)


if __name__ == "__main__":
    main()
