import csv
import random
from datetime import date, timedelta
from pathlib import Path


# ============================================================
# PROJECT SETTINGS
# ============================================================

RANDOM_SEED = 42
NUMBER_OF_RECORDS = 5000

# Resolve the project folder from this script's location.
# Expected location:
# healthcare-operations-analytics-dashboard/python/generate_dataset.py
LOCAL_PROJECT_ROOT = Path(__file__).resolve().parent.parent

START_DATE = date(2024, 1, 1)
END_DATE = date(2025, 12, 31)

random.seed(RANDOM_SEED)


# ============================================================
# CONFIGURATION
# ============================================================

DEPARTMENT_PROFILES = {
    "Emergency": {
        "wait": (45, 120),
        "cost": (5000, 25000),
        "satisfaction": (5, 9),
        "length_of_stay": (1, 5),
        "base_readmission_probability": 0.11,
    },
    "Cardiology": {
        "wait": (20, 60),
        "cost": (8000, 40000),
        "satisfaction": (7, 10),
        "length_of_stay": (2, 7),
        "base_readmission_probability": 0.14,
    },
    "Oncology": {
        "wait": (20, 50),
        "cost": (15000, 50000),
        "satisfaction": (7, 10),
        "length_of_stay": (3, 10),
        "base_readmission_probability": 0.12,
    },
    "Pediatrics": {
        "wait": (5, 30),
        "cost": (500, 6000),
        "satisfaction": (8, 10),
        "length_of_stay": (1, 4),
        "base_readmission_probability": 0.03,
    },
    "Orthopedics": {
        "wait": (15, 50),
        "cost": (3000, 18000),
        "satisfaction": (7, 10),
        "length_of_stay": (2, 6),
        "base_readmission_probability": 0.06,
    },
    "Neurology": {
        "wait": (20, 70),
        "cost": (5000, 25000),
        "satisfaction": (6, 9),
        "length_of_stay": (2, 8),
        "base_readmission_probability": 0.10,
    },
    "General Medicine": {
        "wait": (30, 90),
        "cost": (1500, 10000),
        "satisfaction": (6, 9),
        "length_of_stay": (1, 7),
        "base_readmission_probability": 0.09,
    },
}

PROVIDER_PROFILES = {
    "Emergency": {
        "Dr. Maya Brooks": {
            "wait_modifier": -6,
            "cost_multiplier": 1.03,
            "satisfaction_modifier": 0.3,
            "readmission_modifier": -0.01,
            "los_modifier": 0,
        },
        "Dr. Ethan Cole": {
            "wait_modifier": 4,
            "cost_multiplier": 0.98,
            "satisfaction_modifier": -0.2,
            "readmission_modifier": 0.01,
            "los_modifier": 0,
        },
        "Dr. Lena Ortiz": {
            "wait_modifier": -2,
            "cost_multiplier": 1.01,
            "satisfaction_modifier": 0.2,
            "readmission_modifier": -0.005,
            "los_modifier": -1,
        },
        "Dr. Noah Reed": {
            "wait_modifier": 7,
            "cost_multiplier": 1.05,
            "satisfaction_modifier": -0.3,
            "readmission_modifier": 0.015,
            "los_modifier": 1,
        },
    },
    "Cardiology": {
        "Dr. Priya Shah": {
            "wait_modifier": -4,
            "cost_multiplier": 1.06,
            "satisfaction_modifier": 0.4,
            "readmission_modifier": -0.015,
            "los_modifier": 0,
        },
        "Dr. Marcus Lee": {
            "wait_modifier": 3,
            "cost_multiplier": 0.97,
            "satisfaction_modifier": -0.1,
            "readmission_modifier": 0.01,
            "los_modifier": 1,
        },
        "Dr. Elena Rossi": {
            "wait_modifier": -1,
            "cost_multiplier": 1.02,
            "satisfaction_modifier": 0.2,
            "readmission_modifier": -0.005,
            "los_modifier": 0,
        },
        "Dr. Daniel Kim": {
            "wait_modifier": 5,
            "cost_multiplier": 1.04,
            "satisfaction_modifier": -0.2,
            "readmission_modifier": 0.015,
            "los_modifier": 1,
        },
    },
    "Oncology": {
        "Dr. Amelia Grant": {
            "wait_modifier": -3,
            "cost_multiplier": 1.05,
            "satisfaction_modifier": 0.4,
            "readmission_modifier": -0.01,
            "los_modifier": 0,
        },
        "Dr. Samuel Price": {
            "wait_modifier": 2,
            "cost_multiplier": 0.98,
            "satisfaction_modifier": -0.1,
            "readmission_modifier": 0.005,
            "los_modifier": 1,
        },
        "Dr. Nina Patel": {
            "wait_modifier": -1,
            "cost_multiplier": 1.03,
            "satisfaction_modifier": 0.3,
            "readmission_modifier": -0.005,
            "los_modifier": 0,
        },
        "Dr. Owen Clark": {
            "wait_modifier": 4,
            "cost_multiplier": 1.01,
            "satisfaction_modifier": -0.2,
            "readmission_modifier": 0.01,
            "los_modifier": 1,
        },
    },
    "Pediatrics": {
        "Dr. Sofia Martinez": {
            "wait_modifier": -3,
            "cost_multiplier": 1.02,
            "satisfaction_modifier": 0.3,
            "readmission_modifier": -0.01,
            "los_modifier": 0,
        },
        "Dr. Caleb Turner": {
            "wait_modifier": 2,
            "cost_multiplier": 0.97,
            "satisfaction_modifier": -0.1,
            "readmission_modifier": 0.005,
            "los_modifier": 0,
        },
        "Dr. Grace Nguyen": {
            "wait_modifier": -1,
            "cost_multiplier": 1.01,
            "satisfaction_modifier": 0.2,
            "readmission_modifier": -0.005,
            "los_modifier": -1,
        },
        "Dr. Henry Walsh": {
            "wait_modifier": 3,
            "cost_multiplier": 1.04,
            "satisfaction_modifier": -0.2,
            "readmission_modifier": 0.01,
            "los_modifier": 1,
        },
    },
    "Orthopedics": {
        "Dr. Liam Foster": {
            "wait_modifier": -3,
            "cost_multiplier": 1.04,
            "satisfaction_modifier": 0.3,
            "readmission_modifier": -0.01,
            "los_modifier": 0,
        },
        "Dr. Ava Morgan": {
            "wait_modifier": 2,
            "cost_multiplier": 0.98,
            "satisfaction_modifier": -0.1,
            "readmission_modifier": 0.005,
            "los_modifier": 1,
        },
        "Dr. Isaac Bennett": {
            "wait_modifier": -1,
            "cost_multiplier": 1.01,
            "satisfaction_modifier": 0.2,
            "readmission_modifier": -0.005,
            "los_modifier": 0,
        },
        "Dr. Chloe Simmons": {
            "wait_modifier": 4,
            "cost_multiplier": 1.03,
            "satisfaction_modifier": -0.2,
            "readmission_modifier": 0.01,
            "los_modifier": 1,
        },
    },
    "Neurology": {
        "Dr. Vivian Chen": {
            "wait_modifier": -4,
            "cost_multiplier": 1.05,
            "satisfaction_modifier": 0.3,
            "readmission_modifier": -0.01,
            "los_modifier": 0,
        },
        "Dr. Julian Hayes": {
            "wait_modifier": 3,
            "cost_multiplier": 0.98,
            "satisfaction_modifier": -0.1,
            "readmission_modifier": 0.01,
            "los_modifier": 1,
        },
        "Dr. Layla Ahmed": {
            "wait_modifier": -1,
            "cost_multiplier": 1.02,
            "satisfaction_modifier": 0.2,
            "readmission_modifier": -0.005,
            "los_modifier": 0,
        },
        "Dr. Connor Blake": {
            "wait_modifier": 5,
            "cost_multiplier": 1.04,
            "satisfaction_modifier": -0.2,
            "readmission_modifier": 0.015,
            "los_modifier": 1,
        },
    },
    "General Medicine": {
        "Dr. Rachel Adams": {
            "wait_modifier": -5,
            "cost_multiplier": 1.02,
            "satisfaction_modifier": 0.3,
            "readmission_modifier": -0.01,
            "los_modifier": 0,
        },
        "Dr. Thomas Green": {
            "wait_modifier": 4,
            "cost_multiplier": 0.97,
            "satisfaction_modifier": -0.1,
            "readmission_modifier": 0.01,
            "los_modifier": 1,
        },
        "Dr. Irene Davis": {
            "wait_modifier": -2,
            "cost_multiplier": 1.01,
            "satisfaction_modifier": 0.2,
            "readmission_modifier": -0.005,
            "los_modifier": 0,
        },
        "Dr. Michael Stone": {
            "wait_modifier": 6,
            "cost_multiplier": 1.03,
            "satisfaction_modifier": -0.2,
            "readmission_modifier": 0.015,
            "los_modifier": 1,
        },
    },
}

DEPARTMENT_DISTRIBUTION = {
    "Emergency": 0.25,
    "Cardiology": 0.15,
    "Oncology": 0.10,
    "Pediatrics": 0.20,
    "Orthopedics": 0.10,
    "Neurology": 0.10,
    "General Medicine": 0.10,
}

GENDER_DISTRIBUTION = {
    "Female": 0.51,
    "Male": 0.48,
    "Other": 0.01,
}

AGE_GROUP_DISTRIBUTION = {
    "0-17": 0.18,
    "18-29": 0.12,
    "30-44": 0.18,
    "45-59": 0.20,
    "60-74": 0.20,
    "75+": 0.12,
}

INSURANCE_DISTRIBUTION = {
    "Private": 0.45,
    "Medicare": 0.28,
    "Medicaid": 0.20,
    "Self-Pay": 0.07,
}
# ============================================================
# HELPER FUNCTIONS
# ============================================================

def weighted_choice(distribution):
    """Return one value using the supplied probability distribution."""
    return random.choices(
        population=list(distribution.keys()),
        weights=list(distribution.values()),
        k=1,
    )[0]


def generate_age():
    """Generate age using a non-uniform hospital population distribution."""
    age_group = weighted_choice(AGE_GROUP_DISTRIBUTION)

    age_ranges = {
        "0-17": (1, 17),
        "18-29": (18, 29),
        "30-44": (30, 44),
        "45-59": (45, 59),
        "60-74": (60, 74),
        "75+": (75, 95),
    }

    return random.randint(*age_ranges[age_group])


def get_age_group(age):
    if age < 18:
        return "0-17"
    if age < 30:
        return "18-29"
    if age < 45:
        return "30-44"
    if age < 60:
        return "45-59"
    if age < 75:
        return "60-74"
    return "75+"


def generate_insurance(age):
    """
    Generate insurance based partly on age.

    Medicare becomes much more likely for older patients,
    while Medicaid is more common among pediatric patients.
    """

    if age >= 65:
        distribution = {
            "Private": 0.18,
            "Medicare": 0.68,
            "Medicaid": 0.09,
            "Self-Pay": 0.05,
        }
    elif age < 18:
        distribution = {
            "Private": 0.52,
            "Medicare": 0.01,
            "Medicaid": 0.42,
            "Self-Pay": 0.05,
        }
    else:
        distribution = {
            "Private": 0.58,
            "Medicare": 0.05,
            "Medicaid": 0.25,
            "Self-Pay": 0.12,
        }

    return weighted_choice(distribution)


def generate_admission_date():
    date_range_days = (END_DATE - START_DATE).days

    return START_DATE + timedelta(
        days=random.randint(0, date_range_days)
    )


def calculate_readmission_probability(
    department,
    age,
    length_of_stay,
    insurance,
    satisfaction_score,
):
    """
    Estimate readmission risk from several synthetic risk factors.

    This is designed to create believable variation rather than
    represent a validated clinical prediction model.
    """

    probability = DEPARTMENT_PROFILES[department][
        "base_readmission_probability"
    ]

    # Older patients have greater readmission risk.
    if age >= 75:
        probability += 0.05
    elif age >= 65:
        probability += 0.03
    elif age < 18:
        probability -= 0.01

    # Longer stays may indicate more complex cases.
    if length_of_stay >= 8:
        probability += 0.04
    elif length_of_stay >= 5:
        probability += 0.02

    # Add modest insurance-related variation.
    if insurance == "Medicare":
        probability += 0.02
    elif insurance == "Medicaid":
        probability += 0.01

    # Lower satisfaction can act as a proxy for care-transition issues.
    if satisfaction_score <= 6:
        probability += 0.02
    elif satisfaction_score >= 9:
        probability -= 0.01

    # Keep probabilities within a reasonable range.
    return max(0.01, min(probability, 0.25))


# ============================================================
# DATA GENERATION
# ============================================================

def generate_encounter(record_number):
    patient_id = f"P{record_number:05d}"

    department = weighted_choice(DEPARTMENT_DISTRIBUTION)

    provider = random.choice(
        list(PROVIDER_PROFILES[department].keys())
    )
    provider_profile = PROVIDER_PROFILES[department][provider]

    gender = weighted_choice(GENDER_DISTRIBUTION)

    age = generate_age()
    age_group = get_age_group(age)
    insurance = generate_insurance(age)

    admission_date = generate_admission_date()

    profile = DEPARTMENT_PROFILES[department]

    length_of_stay = random.randint(
        *profile["length_of_stay"]
    )
    length_of_stay += provider_profile["los_modifier"]
    length_of_stay = max(1, length_of_stay)

    discharge_date = admission_date + timedelta(
        days=length_of_stay
    )

    wait_time_minutes = random.randint(
        *profile["wait"]
    )
    wait_time_minutes += provider_profile["wait_modifier"]
    wait_time_minutes = max(5, wait_time_minutes)

    satisfaction_score = random.randint(
        *profile["satisfaction"]
    )
    satisfaction_score += provider_profile["satisfaction_modifier"]
    satisfaction_score = round(
        max(5, min(10, satisfaction_score)),
        1,
    )

    treatment_cost = random.uniform(
        *profile["cost"]
    )
    treatment_cost *= provider_profile["cost_multiplier"]
    treatment_cost = round(treatment_cost, 2)

    readmission_probability = calculate_readmission_probability(
        department=department,
        age=age,
        length_of_stay=length_of_stay,
        insurance=insurance,
        satisfaction_score=satisfaction_score,
    )

    readmission_probability += provider_profile[
        "readmission_modifier"
    ]
    readmission_probability = max(
        0.01,
        min(0.50, readmission_probability),
    )

    readmitted_30_days = random.choices(
        population=["Yes", "No"],
        weights=[
            readmission_probability,
            1 - readmission_probability,
        ],
        k=1,
    )[0]

    return {
        "PatientID": patient_id,
        "Department": department,
        "Provider": provider,
        "Insurance": insurance,
        "Gender": gender,
        "Age": age,
        "AgeGroup": age_group,
        "AdmissionDate": admission_date.isoformat(),
        "DischargeDate": discharge_date.isoformat(),
        "LengthOfStay": length_of_stay,
        "WaitTimeMinutes": wait_time_minutes,
        "Readmitted30Days": readmitted_30_days,
        "SatisfactionScore": satisfaction_score,
        "TreatmentCost": treatment_cost,
    }


def generate_dataset(number_of_records):
    return [
        generate_encounter(record_number)
        for record_number in range(1, number_of_records + 1)
    ]


def save_dataset(dataset):
    """Save the generated dataset to the local Desktop project folder."""

    if not dataset:
        raise ValueError("The dataset is empty. No CSV file was created.")

    output_file = (
        LOCAL_PROJECT_ROOT
        / "data"
        / "raw"
        / "hospital_encounters.csv"
    ).resolve()

    output_file.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with open(
        output_file,
        "w",
        newline="",
        encoding="utf-8",
    ) as csvfile:
        writer = csv.DictWriter(
            csvfile,
            fieldnames=dataset[0].keys(),
        )

        writer.writeheader()
        writer.writerows(dataset)

    return output_file


# ============================================================
# RUN SCRIPT
# ============================================================

dataset = generate_dataset(NUMBER_OF_RECORDS)
output_file = save_dataset(dataset)

print(f"Generated {len(dataset):,} records.")
print(f"Dataset saved to:\n{output_file}")