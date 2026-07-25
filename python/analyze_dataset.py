from pathlib import Path

import pandas as pd


# Build the file path relative to this script
csv_path = (
    Path(__file__).parent.parent
    / "data"
    / "raw"
    / "hospital_encounters.csv"
)

# Confirm where Python is looking
print(f"Reading dataset from:\n{csv_path.resolve()}\n")

# Stop with a clearer message if the file is missing
if not csv_path.exists():
    raise FileNotFoundError(
        "The dataset was not found. Run generate_dataset.py first.\n"
        f"Expected location:\n{csv_path.resolve()}"
    )

df = pd.read_csv(csv_path)


print("Overall readmission distribution:")
print(
    df["Readmitted30Days"]
    .value_counts(normalize=True)
    .mul(100)
    .round(1)
    .astype(str)
    + "%"
)

print("\nReadmission rate by department:")
readmission_by_department = (
    df.assign(
        Readmitted=df["Readmitted30Days"].eq("Yes")
    )
    .groupby("Department")["Readmitted"]
    .mean()
    .mul(100)
    .round(1)
    .sort_values(ascending=False)
)

print(readmission_by_department.astype(str) + "%")


print("\nGender distribution:")
print(
    df["Gender"]
    .value_counts(normalize=True)
    .mul(100)
    .round(1)
    .astype(str)
    + "%"
)


print("\nInsurance distribution:")
print(
    df["Insurance"]
    .value_counts(normalize=True)
    .mul(100)
    .round(1)
    .astype(str)
    + "%"
)


print("\nAge-group distribution:")
print(
    df["AgeGroup"]
    .value_counts(normalize=True)
    .mul(100)
    .round(1)
    .astype(str)
    + "%"
)