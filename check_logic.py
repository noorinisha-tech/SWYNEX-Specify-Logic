#!/usr/bin/env python3
"""Validate the Task 1 digital-controller logic using the supplied practice CSV."""
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "input" / "practice-data.csv"
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

FIELDS = ["case_id", "reset", "enable", "input_a", "input_b", "expected_output"]

def logic(reset, enable, input_a, input_b):
    # Reject missing/non-binary values instead of silently treating them as 0.
    if any(value not in (0, 1) for value in (reset, enable, input_a, input_b)):
        raise ValueError("All inputs must be present and binary (0 or 1)")
    # Reset is active HIGH: when reset=1, output is forced low.
    return int((reset == 0) and (enable == 1) and (input_a == 1) and (input_b == 1))

def read_rows():
    with INPUT.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != FIELDS:
            raise ValueError(f"Unexpected columns: {reader.fieldnames}")
        return list(reader)

def main():
    rows = read_rows()
    truth_rows = []
    log = []
    mismatches = 0
    for row in rows:
        vals = {}
        for field in FIELDS[1:]:
            value = row[field].strip()
            if value not in {"0", "1"}:
                raise ValueError(f"{row['case_id']}: {field} must be 0 or 1")
            vals[field] = int(value)
        observed = logic(vals["reset"], vals["enable"], vals["input_a"], vals["input_b"])
        expected = vals["expected_output"]
        status = "PASS" if observed == expected else "FAIL"
        mismatches += status == "FAIL"
        truth_rows.append([row["case_id"], vals["reset"], vals["enable"], vals["input_a"],
                           vals["input_b"], expected, observed, status])
        log.append(f"{row['case_id']}: expected={expected}, observed={observed} -> {status}")
    with (OUT/"truth_table.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["case_id","reset","enable","input_a","input_b","expected_output","observed_output","status"])
        w.writerows(truth_rows)

    # Validation evidence: normal case, reset case, and rejected invalid input.
    normal = logic(0,1,1,1)
    reset_case = logic(1,1,1,1)
    try:
        invalid = logic(0,1,None,1)
        invalid_result = "NOT REJECTED"
    except Exception:
        invalid_result = "REJECTED"
    validation = [
        ["V01","Normal: reset=0, enable=1, A=1, B=1","1",str(normal),
         "PASS" if normal == 1 else "FAIL","check_logic.py logic() result"],
        ["V02","Reset asserted: reset=1, enable=1, A=1, B=1","0",str(reset_case),
         "PASS" if reset_case == 0 else "FAIL","check_logic.py logic() result"],
        ["V03","Missing input A (None)","REJECTED",invalid_result,
         "PASS" if invalid_result == "REJECTED" else "FAIL","Input validity check; missing value must not be silently converted"]
    ]
    with (OUT/"validation.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["test_id","test_case","expected","observed","pass_fail","evidence"]); w.writerows(validation)
    with (OUT/"test_log.txt").open("w", encoding="utf-8") as f:
        f.write("VLSI TASK 1 - SPECIFY LOGIC - TEST LOG\n")
        f.write(f"Practice rows checked: {len(rows)}\n")
        f.write(f"Mismatches: {mismatches}\n")
        f.write("\nPRACTICE DATA CHECKS\n" + "\n".join(log) + "\n")
        f.write("\nVALIDATION CASES\n")
        for v in validation:
            f.write(f"{v[0]}: expected={v[2]}, observed={v[3]} -> {v[4]} | {v[5]}\n")
        f.write("\n")
        f.write("OVERALL: " + ("PASS" if mismatches == 0 and all(v[4]=="PASS" for v in validation) else "REVIEW REQUIRED") + "\n")
    print(f"Rows checked: {len(rows)}")
    print(f"Mismatches: {mismatches}")
    print("Validation cases: " + ", ".join(v[4] for v in validation))
    print("Outputs written to output/")
    if mismatches or any(v[4] != "PASS" for v in validation):
        raise SystemExit(1)

if __name__ == "__main__":
    main()
