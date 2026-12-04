"""Student Performance Analysis API  (Lab 3 - FastAPI + OpenAPI)."""
from pathlib import Path
from typing import Optional

import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

DATA_PATH = Path(__file__).parent / "data" / "students.csv"
NUMERIC_COLS = ["study_hours_per_week", "attendance_percent",
                "previous_score", "final_score"]

app = FastAPI(
    title="Student Performance Analysis API",
    description="Explore, clean and analyse student performance data.",
    version="1.0.0",
)


def load_data() -> pd.DataFrame:
    if not DATA_PATH.exists():
        raise HTTPException(status_code=500, detail="Dataset file not found.")
    return pd.read_csv(DATA_PATH)


def check_column(column: str) -> str:
    if column not in NUMERIC_COLS:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid column '{column}'. Choose from {NUMERIC_COLS}.")
    return column


def grade_for(score: float) -> str:
    for cutoff, g in [(90, "A"), (80, "B"), (70, "C"), (60, "D"), (50, "E")]:
        if score >= cutoff:
            return g
    return "F"


# ---------- Pydantic model for POST input validation ----------
class StudentInput(BaseModel):
    study_hours_per_week: float = Field(..., ge=0, le=60, example=7.5)
    attendance_percent: float = Field(..., ge=0, le=100, example=85)
    previous_score: float = Field(..., ge=0, le=100, example=68)


# ---------- Endpoints ----------
@app.get("/", tags=["Home"])
def home():
    """Welcome endpoint."""
    return {"message": "Welcome to the Student Performance Analysis API",
            "docs": "/docs", "redoc": "/redoc", "openapi": "/openapi.json"}


@app.get("/students", tags=["Data"])
def list_students(limit: int = Query(10, ge=1, le=100),
                  min_score: Optional[float] = Query(None, ge=0, le=100)):
    """Return students, optionally filtered by minimum final score."""
    df = load_data()
    if min_score is not None:
        df = df[df["final_score"] >= min_score]
    return {"count": len(df), "students": df.head(limit).to_dict("records")}


@app.get("/students/{student_id}", tags=["Data"])
def get_student(student_id: int):
    """Return one student by id (404 if not found)."""
    df = load_data()
    row = df[df["student_id"] == student_id]
    if row.empty:
        raise HTTPException(status_code=404, detail="Student not found.")
    return row.iloc[0].replace({np.nan: None}).to_dict()


# ---------- Custom action 1: descriptive statistics ----------
@app.get("/actions/statistics", tags=["Custom Actions"])
def descriptive_statistics(column: str = "final_score"):
    """Mean, median, std, min, max, quartiles and skewness of a column."""
    s = load_data()[check_column(column)].dropna()
    return {"column": column, "count": int(s.count()),
            "mean": round(s.mean(), 2), "median": round(s.median(), 2),
            "std": round(s.std(), 2), "min": s.min(), "max": s.max(),
            "q1": s.quantile(0.25), "q3": s.quantile(0.75),
            "skewness": round(s.skew(), 2)}


# ---------- Custom action 2: missing values + outliers ----------
@app.get("/actions/data-quality", tags=["Custom Actions"])
def data_quality():
    """Report missing values per column."""
    df = load_data()
    return {"rows": len(df),
            "missing_values": df.isna().sum().to_dict()}


@app.get("/actions/outliers", tags=["Custom Actions"])
def detect_outliers(column: str = "final_score",
                    factor: float = Query(1.5, gt=0, le=5)):
    """Detect outliers with the IQR rule (Q1 - f*IQR, Q3 + f*IQR)."""
    df = load_data()
    s = df[check_column(column)].dropna()
    q1, q3 = s.quantile(0.25), s.quantile(0.75)
    iqr = q3 - q1
    low, high = q1 - factor * iqr, q3 + factor * iqr
    out = df[(df[column] < low) | (df[column] > high)]
    return {"column": column, "lower_bound": round(low, 2),
            "upper_bound": round(high, 2), "outlier_count": len(out),
            "outliers": out.to_dict("records")}


# ---------- Custom action 3: correlation ----------
@app.get("/actions/correlation", tags=["Custom Actions"])
def correlation():
    """Pearson correlation of every numeric feature with final_score."""
    corr = load_data()[NUMERIC_COLS].corr()["final_score"].drop("final_score")
    return {"correlation_with_final_score": corr.round(3).to_dict()}


# ---------- Custom action 4 (POST): predict final score ----------
@app.post("/actions/predict", tags=["Custom Actions"])
def predict_score(student: StudentInput):
    """Linear-regression prediction of final score (NumPy least squares)."""
    df = load_data().dropna()
    features = ["study_hours_per_week", "attendance_percent", "previous_score"]
    X = np.column_stack([np.ones(len(df)), df[features].values])
    y = df["final_score"].values
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    x_new = np.array([1, student.study_hours_per_week,
                      student.attendance_percent, student.previous_score])
    pred = float(np.clip(x_new @ coef, 0, 100))
    percentile = float((df["final_score"] < pred).mean() * 100)
    return {"predicted_final_score": round(pred, 2),
            "predicted_grade": grade_for(pred),
            "class_percentile": round(percentile, 1),
            "status": "Pass" if pred >= 50 else "At risk"}
