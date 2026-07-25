from pathlib import Path

import pandas as pd

csv_path = (
    Path(__file__).parent.parent
    / "data"
    / "raw"
    / "hospital_encounters.csv"
)

print(f"Validating dataset from:\n{csv_path.resolve()}\n")

if not csv_path.exists():
    raise FileNotFoundError(
        "The dataset was not found. Run python/generate_dataset.py first.\n"
        f"Expected location:\n{csv_path.resolve()}"
    )

df = pd.read_csv(csv_path)

print("\nProviders by department:")
print(
    df.groupby("Department")["Provider"]
    .unique()
    .to_string()
)

print("\nMinimum values:")
print("Minimum wait:", df["WaitTimeMinutes"].min())
print("Minimum length of stay:", df["LengthOfStay"].min())
print("Minimum satisfaction:", df["SatisfactionScore"].min())
print("Maximum satisfaction:", df["SatisfactionScore"].max())

print("\nAverage metrics by provider:")
print(
    df.groupby(["Department", "Provider"])
    .agg(
        PatientCount=("PatientID", "count"),
        AverageWait=("WaitTimeMinutes", "mean"),
        AverageCost=("TreatmentCost", "mean"),
        AverageSatisfaction=("SatisfactionScore", "mean"),
        AverageLengthOfStay=("LengthOfStay", "mean"),
        ReadmissionRate=(
            "Readmitted30Days",
            lambda x: (x == "Yes").mean()
        ),
    )
    .round(2)
    .to_string()
)