# VLSI Design Internship — Task 1: Specify Logic

**Submitted by:** SANAH NISHA  
**Project:** Simulated Digital Controller — Logic Specification  
**Task output:** Truth table, clock/reset assumptions, validation evidence and reproducible workflow.

## 1. Objective
Specify and verify a simple combinational digital-controller output using the supplied synthetic practice dataset.

## 2. Logic equation
`Y = NOT(reset) AND enable AND input_a AND input_b`

Equivalently: `Y = ¬reset · enable · input_a · input_b`.

The output is HIGH only when reset is deasserted (`reset=0`) and enable, input_a and input_b are all HIGH (`1`).

## 3. Signal assumptions
- All inputs are single-bit binary signals (`0` or `1`).
- `reset` is **active HIGH**: `reset=1` forces the output LOW.
- Reset is treated as an overriding control in this logic specification.
- `enable=0` forces the output LOW.
- `input_a` and `input_b` must both be HIGH for a HIGH output.
- The task brief does not define a clocked state element or timing behavior. Therefore this implementation models a **combinational** function; no clock edge, setup/hold time, or reset-release synchronization is assumed.
- Missing or non-binary values are invalid and are rejected, not silently replaced.

## 4. Truth table
The complete 16-row truth table is in `output/truth_table.csv`. It contains the supplied input combinations, expected output, calculated output and comparison status.

## 5. Validation
`output/validation.csv` records three checks:
1. Normal asserted-input case: expected output 1.
2. Reset asserted: expected output 0.
3. Missing input: expected behavior is rejection, not silent substitution.

`output/test_log.txt` records the run summary and row-by-row evidence. The practice dataset contains 16 rows.

## 6. Tools and reproduction
Requirements: Python 3 (standard library only).

From the repository root, run:

```bash
python check_logic.py
```

The script reads `input/practice-data.csv` and generates:
- `output/truth_table.csv`
- `output/validation.csv`
- `output/test_log.txt`

## 7. Original-to-output workflow
1. Preserve the supplied source data in `input/practice-data.csv`.
2. Preserve the field definitions in `input/data-dictionary.csv`.
3. Run `check_logic.py` without changing the source data.
4. Review generated files in `output/`.
5. Compare expected and observed outputs; investigate any FAIL result.

## 8. Limitations
This is a simulated educational exercise using synthetic practice values. It is not a physical circuit implementation or a production controller. The task brief does not specify clocked behavior, propagation delay, metastability, or a particular HDL target.

## 9. Files
- `input/`: original practice data and data dictionary.
- `output/`: generated truth table, validation evidence and test log.
- `check_logic.py`: reproducible validation script.
- `validation-template.csv`: supplied-style blank template for additional tests.
- `Task1_Submission_Report.pdf`: printable project report.
