from fastapi import FastAPI
import pandas as pd
from pathlib import Path

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "students.csv"


@app.get("/students")
def get_students():
    df = pd.read_csv(DATA_FILE)

    df["Average"] = (
        df[["Math", "Science", "English"]]
        .mean(axis=1)
        .round(2)
    )

    return df.to_dict(orient="records")