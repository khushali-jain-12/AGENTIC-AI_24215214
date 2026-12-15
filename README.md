# Lab 04 – Semantic Kernel Service Wrapper with Function Chains

**Name:** <your name>  **Reg. No.:** <your registration number>

## Problem statement & objectives
Automate student performance analysis: instead of running each step by hand, a Semantic Kernel
service wrapper chains functions that load, clean, analyse and summarise marks.

## Dataset
`data/students.csv` – 8 students, marks (0–100) in math, science, english. Includes deliberate
missing values (Diya, Kabir) and an invalid mark (Ishita math = 105) to test cleaning.

## Installation & execution
```
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Functions (plugins/)
| Plugin | Function | Purpose |
|---|---|---|
| data | load_data | Read CSV, validate columns, return JSON |
| data | clean_data | Mark invalid marks as missing, impute with subject mean |
| analysis | calculate_marks | Average + category (Excellent/Good/Average/Needs Improvement) |
| report | generate_summary | Text report: class stats, top/lowest, distribution |

## Chain architecture
```
CSV path -> data.load_data -> data.clean_data -> analysis.calculate_marks -> report.generate_summary -> outputs/report.txt
```
Each output (JSON string) becomes the input of the next function.

## Service wrapper (service_wrapper.py)
`StudentAnalysisService` creates the Kernel, registers the three plugins, and exposes
`run_function` (single call + validation), `run_chain` (sequential chaining, prints intermediate
results, wraps errors with the failing step) and `analyse_students` (the full chain).

## Sample output
See `outputs/report.txt` and `outputs/run_log.txt`.

## Testing results
1. Single function – works. 2. Full chain – works. 3. Missing file – caught with step info.
4. Empty input – caught by validation. <add more: wrong columns, empty CSV, text in marks>

## Learning outcomes
<write in your own words>
