"""Run each submission against a fixed shopping scenario. Does not modify student files."""
import os
import subprocess
import sys
import textwrap
from pathlib import Path

SRC = Path(r"C:\Users\User\Documents\python-grader\src")
OUT = Path(r"C:\Users\User\Documents\python-grader\run_logs")
OUT.mkdir(exist_ok=True)

# stdin lines for: two of the first item (or equivalent), one bad choice, checkout,
# a payment that is too small, then a payment that covers the total.
SCENARIOS = {
    "adeyemiraymonet_15908_3014534_RA_Final Project Deliverable #2.py": ["A", "A", "Z", "G", "20", "40"],
    "blantonchelsey_7891_3014542_Deliverable_2.py": ["A", "A", "Z", "F", "10", "50"],
    "bylesashleigh_7578_3014611_deliverable_number_2.py": ["A1", "A1", "ZZ", "0", "1", "20"],
    "christophersaraina_11590_3011506_blush_and_flow_boutique_saraina_christopher_final_project_deliverable_2.py": ["A", "A", "Z", "F", "1", "10"],
    "givensnia_7986_3014536_Vending_Machine_Project.py": ["A", "A", "Z", "G", "1", "20"],
    "glassgabrielle_7559_3014400_project_2_glass.py": ["1", "2", "1", "1", "9", "0", "1", "20"],
    "hallkaia_7092_3013904_Kaia_Hall_Final_Project_Deliverable_2.py": ["1", "2", "x", "1", "1", "0", "1", "10"],
    "harichaegypt_11900_3014527_Egypt_H deliv2.py": ["A", "A", "Z", "F", "1", "20"],
    "harpekelsey_7938_3009596_Project_2_Deliverable_2_(Harpe_House)_(1).py": ["1", "1", "6", "0.5", "Test Scent", "5", "20"],
    "jarretttori_8514_3012391_tori_jarrett_beauty_bar_final.py": ["1", "1", "x", "0", "1", "20"],
    "jonesmikayla_7590_3014030_Project_2_Deliverable_2.py": ["1", "1", "9", "0", "1", "40"],
    "kelleyzaleigha_15774_3013829_PocketPerfumesVending.py": ["1", "1", "9", "0", "1", "40"],
    "martinkristin_11484_3014016_vending_machine_project.py": ["A", "A", "Z", "F", "1", "10"],
    "mcguffietedesia_7097_3013823_project 2 alg. 2.py": ["A1", "A1", "ZZ", "0", "10", "200"],
    "mereusalexandra_8517_3014571_Alex's_Crave_Cave.py": ["A", "A", "Z", "F", "1", "10"],
    "mooremaya_8088_3013703_final_project.py": ["A", "A", "F", "20", "80"],
    "phillipmilaya_3919_3009586_comp_sci_project.py": ["1", "1", "9", "checkout", "1", "20"],
    "piersonmakaila_11420_3013541_deliverable2.py": ["A", "A", "Z", "F", "1", "20"],
    "rowegabrielle_7765_3014393_gabriellerowe_2.py": ["A", "1", "Z", "F", "1", "10"],
    "scottnia_LATE_8523_3014765_Untitled13_(1).py": ["A", "A", "Z", "F", "1", "20"],
    "virgocara_8535_3014573_project_2_deliverable_2.py": ["A", "A", "Z", "G", "1", "20"],
    "watsonimani_12174_3014036_imani'sBookstore.py": ["A", "2", "Z", "N", "10", "50"],
}

EXTRAS = {
    "adeyemi_exact": (
        "adeyemiraymonet_15908_3014534_RA_Final Project Deliverable #2.py",
        ["B", "B", "G", "53"],
    ),
    "hall_empty": (
        "hallkaia_7092_3013904_Kaia_Hall_Final_Project_Deliverable_2.py",
        ["0"],
    ),
    "moore_checkout_crash": (
        "mooremaya_8088_3013703_final_project.py",
        ["A", "F"],
    ),
    "martin_bad_payment": (
        "martinkristin_11484_3014016_vending_machine_project.py",
        ["A", "F", "abc"],
    ),
    "mcguffie_bad_payment": (
        "mcguffietedesia_7097_3013823_project 2 alg. 2.py",
        ["C1", "0", "abc"],
    ),
    "moore_exactish": (
        "mooremaya_8088_3013703_final_project.py",
        ["A", "D", "F", "85"],
    ),
}

WRAPPER = textwrap.dedent(
    r"""
    import time
    time.sleep = lambda *a, **k: None
    import runpy, sys
    path = sys.argv[1]
    sys.argv = [path]
    runpy.run_path(path, run_name="__main__")
    """
)


def run_one(label, filename, lines, timeout):
    path = SRC / filename
    code = path.read_text(encoding="utf-8")
    # Byles' submitted file ends with a stray backslash and will not compile.
    # Run a copy with only that character removed so the rest can be checked.
    note = ""
    if filename.startswith("byles") and code.rstrip().endswith("\\"):
        code = code.rstrip()[:-1] + "\n"
        note = "NOTE: ran after removing the trailing backslash that prevents the submitted file from starting.\n"
    tmp = OUT / ("_tmp_" + label.replace(" ", "_") + ".py")
    tmp.write_text(code, encoding="utf-8")
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    try:
        proc = subprocess.run(
            [sys.executable, "-c", WRAPPER, str(tmp)],
            input="\n".join(lines) + "\n",
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            env=env,
            cwd=str(OUT),
        )
        body = (
            note
            + "EXIT "
            + str(proc.returncode)
            + "\n--- STDOUT ---\n"
            + (proc.stdout or "")
            + "\n--- STDERR ---\n"
            + (proc.stderr or "")
        )
    except subprocess.TimeoutExpired as e:
        out = e.stdout or ""
        err = e.stderr or ""
        if isinstance(out, bytes):
            out = out.decode("utf-8", "replace")
        if isinstance(err, bytes):
            err = err.decode("utf-8", "replace")
        body = note + "TIMEOUT\n--- STDOUT ---\n" + out + "\n--- STDERR ---\n" + err
    log = OUT / (label.replace(" ", "_") + ".txt")
    log.write_text(body, encoding="utf-8")
    print(label, "->", log.name, "bytes", log.stat().st_size)


def main():
    timeout = 12
    for filename, lines in SCENARIOS.items():
        run_one(filename[:28], filename, lines, timeout)
    for label, (filename, lines) in EXTRAS.items():
        run_one(label, filename, lines, timeout)


if __name__ == "__main__":
    main()
