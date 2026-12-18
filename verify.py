#!/usr/bin/env python3
"""
verify.py - verify the numbers published in this project's README against the raw data.

Run from the repository root:

    python3 verify.py
    python3 verify.py path/to/NYC_Jobs.csv

Every check prints its expected value, the value computed from the CSV, and PASS or
FAIL. A summary follows, and the exit code is 1 if any check fails, so it can be used
in CI or run before publishing an update.

Three bases run through the project, and each check says which one it uses:

    2,148  rows in Data/NYC_Jobs.csv, before any cleaning
    1,116  postings after deduplication: one row per Job ID, keeping the External
           row where a posting appears as both External and Internal
    1,048  postings with an annual salary (Salary Frequency == "Annual"). This is the
           base for every salary figure. Hourly and daily postings are reported
           separately and are never averaged into an annual salary.

Requirements:
    required  python3 3.8+, pandas
    optional  Data/sector_labels.csv, a two-column file (Job_ID,Sector) written by the
              classification stage. Only the sector checks need it. Without the file
              those checks print SKIPPED and every other check still runs.

Usage notes:
    - Nothing is written to disk and no database is used.
    - Sector counts and means depend on the NLP classification, not on arithmetic, so
      they are checked against the committed label file rather than recomputed here.
"""

import os
import sys

import pandas as pd

# ---------------------------------------------------------------- expected values
# Every number the README publishes, in the form it is published.

EXPECTED_ROWS = 2148
EXPECTED_POSTINGS = 1116
EXPECTED_BOTH_TYPES = 1021
EXPECTED_REPEATED_ROWS = 11

EXPECTED_PAY = {"Annual": 1048, "Hourly": 59, "Daily": 9}

# sector: (postings with annual pay, mean annual salary)
EXPECTED_SECTORS = {
    "Software & Technology": (25, 100455.22),
    "Project & Operations Management": (181, 94202.35),
    "Healthcare & Medicine": (89, 93436.71),
    "Customer Support & Administration": (453, 93394.94),
    "Marketing & Sales": (6, 92876.58),
    "Human Resources": (210, 86112.01),
    "Finance & Banking": (20, 83043.40),
    "Education & Training": (64, 80450.38),
}

EXPECTED_LEVELS = {
    "Entry-Level": (758, 80562.25),
    "Mid-Level": (132, 98146.66),
    "Senior": (158, 136801.99),
}

EXPECTED_DATA_ROLES = (19, 93743.05)
EXPECTED_ANNUAL_MEAN = 91255.97
EXPECTED_ANNUAL_MEDIAN = 84027.50
EXPECTED_HOURLY = (59, 25.17)
EXPECTED_DAILY = (9, 375.00)

DATA_ROLE_KEYWORDS = ["data analyst", "data analytics", "data scientist",
                      "business intelligence", "data specialist", "database"]


# --------------------------------------------------------------------- machinery
class Checker:
    def __init__(self):
        self.passed = 0
        self.failed = []
        self.skipped = []

    def stage(self, number, title):
        print()
        print(f"STAGE {number}  {title}")
        print("-" * 78)
        print(f"  {'check':46}{'expected':>13}{'actual':>13}  result")

    def check(self, name, expected, actual, tol=0.0):
        ok = abs(expected - actual) <= tol
        exp_s = f"{expected:,.2f}" if isinstance(expected, float) else f"{expected:,}"
        act_s = f"{actual:,.2f}" if isinstance(actual, float) else f"{actual:,}"
        print(f"  {name:46}{exp_s:>13}{act_s:>13}  {'PASS' if ok else 'FAIL'}")
        if ok:
            self.passed += 1
        else:
            self.failed.append(f"{name}: expected {exp_s}, got {act_s}")

    def skip(self, name, why):
        print(f"  {name:46}{'-':>13}{'-':>13}  SKIPPED ({why})")
        self.skipped.append(name)

    def summary(self):
        print()
        print("=" * 78)
        print(f"SUMMARY  {self.passed} passed, {len(self.failed)} failed, "
              f"{len(self.skipped)} skipped")
        for f in self.failed:
            print("  FAILED:", f)
        if self.skipped:
            print("  skipped:", ", ".join(self.skipped))
        print("=" * 78)
        return 0 if not self.failed else 1


def level3(value):
    """Civil-service level code to the three published tiers."""
    if pd.isna(value):
        return "Unspecified"
    s = str(value).strip().upper()
    if s in ["00", "01", "02", "1", "2", "ENTRY"]:
        return "Entry-Level"
    if s in ["03", "04", "3", "4", "MID"]:
        return "Mid-Level"
    if any(ch in s for ch in ["05", "06", "M", "M1", "M2", "M3", "M4", "M5",
                              "EXECUTIVE", "SENIOR"]):
        return "Senior"
    return "Mid-Level"


def deduplicate(df):
    """One row per Job ID, preferring the External row where both exist."""
    ordered = df.assign(_internal_first=(df["Posting_Type"] != "External").astype(int))
    ordered = ordered.sort_values(["Job_ID", "_internal_first"], kind="mergesort")
    return ordered.drop_duplicates("Job_ID").drop(columns="_internal_first")


def main():
    csv_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join("Data", "NYC_Jobs.csv")
    if not os.path.exists(csv_path):
        print(f"cannot find {csv_path}; run from the repository root or pass the path")
        return 2

    raw = pd.read_csv(csv_path)
    raw.columns = [c.replace(" ", "_") for c in raw.columns]
    raw["From"] = pd.to_numeric(raw["Salary_Range_From"], errors="coerce")
    raw["To"] = pd.to_numeric(raw["Salary_Range_To"], errors="coerce")
    raw["Avg"] = (raw["From"] + raw["To"]) / 2

    c = Checker()
    print("verify.py - NYC Jobs project")
    print(f"data: {csv_path}")

    # ------------------------------------------------------------------ stage 1
    c.stage(1, "Raw file")
    c.check("rows in the CSV", EXPECTED_ROWS, len(raw))
    c.check("distinct Job IDs", EXPECTED_POSTINGS, raw["Job_ID"].nunique())
    both = raw.groupby("Job_ID")["Posting_Type"].nunique()
    c.check("Job IDs listed as both External and Internal", EXPECTED_BOTH_TYPES,
            int((both == 2).sum()))
    pairs = raw.drop_duplicates(["Job_ID", "Posting_Type"])
    c.check("rows repeating an existing Job ID + Posting Type", EXPECTED_REPEATED_ROWS,
            len(raw) - len(pairs))

    # ------------------------------------------------------------------ stage 2
    c.stage(2, "Deduplication - one row per posting")
    postings = deduplicate(raw)
    c.check("postings after deduplication", EXPECTED_POSTINGS, len(postings))
    c.check("  kept as External", 1107,
            int((postings["Posting_Type"] == "External").sum()))
    c.check("  kept as Internal (no External row exists)", 9,
            int((postings["Posting_Type"] == "Internal").sum()))

    # ------------------------------------------------------------------ stage 3
    c.stage(3, "Pay type")
    pay = postings["Salary_Frequency"].value_counts()
    for label, expected in EXPECTED_PAY.items():
        c.check(f"postings paid {label.lower()}", expected, int(pay.get(label, 0)))
    c.check("annual share of postings (percent)", 93.9,
            round(100 * int(pay.get("Annual", 0)) / len(postings), 1), tol=0.05)

    annual = postings[postings["Salary_Frequency"] == "Annual"].copy()
    c.check("postings on the annual salary base", 1048, len(annual))

    # ------------------------------------------------------------------ stage 4
    c.stage(4, "Sector (needs the classification output)")
    labels_path = os.path.join(os.path.dirname(csv_path) or ".", "sector_labels.csv")
    if os.path.exists(labels_path):
        labels = pd.read_csv(labels_path)
        annual = annual.merge(labels, on="Job_ID", how="left")
        if annual["Sector"].isna().any():
            print(f"  note: {int(annual['Sector'].isna().sum())} annual postings have "
                  f"no label in {labels_path}")
        grouped = annual.dropna(subset=["Sector"]).groupby("Sector")["Avg"]
        for sector, (count, mean) in EXPECTED_SECTORS.items():
            print(f"    {sector}")
            c.check("      postings", count, int(grouped.size().get(sector, 0)))
            c.check("      mean annual salary", mean,
                    round(float(grouped.mean().get(sector, 0.0)), 2), tol=0.01)
            c.check("      share of annual postings (%)", round(100 * count / 1048, 2),
                    round(100 * int(grouped.size().get(sector, 0)) / 1048, 2), tol=0.01)
        c.check("total postings across all sectors", 1048, int(grouped.size().sum()))
    else:
        print(f"  no {labels_path} found")
        for sector in EXPECTED_SECTORS:
            c.skip(f"{sector} - count and mean", "no sector_labels.csv")

    # ------------------------------------------------------------------ stage 5
    c.stage(5, "Level")
    annual["Level3"] = annual["Level"].apply(level3)
    by_level = annual.groupby("Level3")["Avg"]
    for level, (count, mean) in EXPECTED_LEVELS.items():
        print(f"    {level}")
        c.check("      postings", count, int(by_level.size().get(level, 0)))
        c.check("      mean annual salary", mean,
                round(float(by_level.mean().get(level, 0.0)), 2), tol=0.01)
    means = by_level.mean()
    gap = (means["Senior"] / means["Entry-Level"] - 1) * 100
    c.check("Senior vs Entry gap (percent)", 69.8, round(float(gap), 1), tol=0.05)

    # ------------------------------------------------------------------ stage 6
    c.stage(6, "Data roles")
    pattern = "|".join(DATA_ROLE_KEYWORDS)
    data_roles = annual[annual["Business_Title"].astype(str).str.contains(
        pattern, case=False, na=False)]
    c.check("data-role postings", EXPECTED_DATA_ROLES[0], len(data_roles))
    c.check("data-role mean annual salary", EXPECTED_DATA_ROLES[1],
            round(float(data_roles["Avg"].mean()), 2), tol=0.01)
    c.check("data-role share of annual postings (percent)", 1.81,
            round(100 * len(data_roles) / len(annual), 2), tol=0.01)

    # ------------------------------------------------------------------ stage 7
    c.stage(7, "Salary summary (annual base only)")
    c.check("mean annual salary", EXPECTED_ANNUAL_MEAN,
            round(float(annual["Avg"].mean()), 2), tol=0.01)
    c.check("median annual salary", EXPECTED_ANNUAL_MEDIAN,
            round(float(annual["Avg"].median()), 2), tol=0.01)
    hourly = postings[postings["Salary_Frequency"] == "Hourly"]["Avg"]
    daily = postings[postings["Salary_Frequency"] == "Daily"]["Avg"]
    c.check("hourly postings", EXPECTED_HOURLY[0], len(hourly))
    c.check("hourly median rate ($/hour)", EXPECTED_HOURLY[1],
            round(float(hourly.median()), 2), tol=0.01)
    c.check("daily postings", EXPECTED_DAILY[0], len(daily))
    c.check("daily median rate ($/day)", EXPECTED_DAILY[1],
            round(float(daily.median()), 2), tol=0.01)

    return c.summary()


if __name__ == "__main__":
    sys.exit(main())
