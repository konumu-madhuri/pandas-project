import pandas as pd
from pathlib import Path

# File paths (production style - no hardcoding chaos)
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "students.csv"
OUTPUT_FILE = BASE_DIR / "output" / "student_report.csv"


def load_data(filepath):
    """Load CSV data into DataFrame"""
    return pd.read_csv(filepath)


def process_data(df):
    """Add calculated columns"""
    df["Average"] = df[["Math", "Science", "English"]].mean(axis=1)
    df["Grade"] = df["Average"].apply(assign_grade)
    return df


def assign_grade(avg):
    """Simple grading logic"""
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    else:
        return "D"


def save_output(df, filepath):
    """Save processed data"""
    df.to_csv(filepath, index=False)


def main():
    print("Loading data...")
    df = load_data(DATA_FILE)

    print("Processing data...")
    df = process_data(df)

    print("\nFinal Report:")
    print(df)

    print("\nTop Student:")
    top = df.loc[df["Average"].idxmax()]
    print(f"{top['Name']} - {top['Average']:.2f}")

    print("\nSaving output...")
    save_output(df, OUTPUT_FILE)

    print("Done ✔")


if __name__ == "__main__":
    main()