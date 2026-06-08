import pandas as pd
import numpy as np

COLUMNS = [
    "Pregnancies", "Glucose", "BloodPressure", "SkinThickness",
    "Insulin", "BMI", "DiabetesPedigreeFunction", "Age", "Outcome"
]

ZERO_AS_MISSING = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]


def load_data(path: str = "data/pima-indians-diabetes_data.txt") -> pd.DataFrame:
    df = pd.read_csv(path, header=None, names=COLUMNS)
    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    for col in ZERO_AS_MISSING:
        df[col] = df[col].replace(0, np.nan)
    return df


def apply_filters(
    df, outcome_filter, age_range, glucose_range, bmi_range, search_text=""
):
    filtered = df.copy()

    if outcome_filter and len(outcome_filter) < 2:
        val = 1 if "Diabetic" in outcome_filter else 0
        filtered = filtered[filtered["Outcome"] == val]

    filtered = filtered[
        (filtered["Age"] >= age_range[0]) & (filtered["Age"] <= age_range[1])
    ]

    g_min, g_max = glucose_range
    mask = filtered["Glucose"].isna() | (
        (filtered["Glucose"] >= g_min) & (filtered["Glucose"] <= g_max)
    )
    filtered = filtered[mask]

    b_min, b_max = bmi_range
    mask_bmi = filtered["BMI"].isna() | (
        (filtered["BMI"] >= b_min) & (filtered["BMI"] <= b_max)
    )
    filtered = filtered[mask_bmi]

    if search_text.strip():
        mask_search = filtered.apply(
            lambda row: search_text.lower() in row.astype(str).str.lower().to_string(),
            axis=1,
        )
        filtered = filtered[mask_search]

    return filtered


def get_summary_stats(df):
    total = len(df)
    diabetic = int(df["Outcome"].sum())
    non_diabetic = total - diabetic
    avg_glucose = df["Glucose"].mean()
    avg_bmi = df["BMI"].mean()
    avg_age = df["Age"].mean()
    return {
        "total": total,
        "diabetic": diabetic,
        "non_diabetic": non_diabetic,
        "avg_glucose": avg_glucose,
        "avg_bmi": avg_bmi,
        "avg_age": avg_age,
    }
