"""Summarise all attendance_YYYY-MM-DD.csv files into a per-student percentage report.

python report.py                -> prints table, writes attendance_report.csv"""
from pathlib import Path

import pandas as pd

students = pd.read_csv("students.csv", dtype=str).drop_duplicates("roll").set_index("roll")
days = sorted(Path(".").glob("attendance_????-??-??.csv"))
if not days:
    raise SystemExit("no attendance files yet")

present = pd.DataFrame(0, index=students.index, columns=[d.stem.split("_")[1] for d in days])
for d in days:
    rolls = pd.read_csv(d, dtype=str)["roll"]
    present.loc[present.index.intersection(rolls), d.stem.split("_")[1]] = 1

report = students.copy()
report["days_present"] = present.sum(axis=1)
report["total_days"] = len(days)
report["percent"] = (100 * report["days_present"] / len(days)).round(1)
report["below_75"] = report["percent"] < 75
report.to_csv("attendance_report.csv")
print(report.sort_values("percent").to_string())
