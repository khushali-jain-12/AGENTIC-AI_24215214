# Lab 3: Student Performance Analysis API (FastAPI)

**Student name:** <YOUR NAME>
**Registration number:** <YOUR REG NO>
**Course:** B.Sc. Data Science – Third Year

## Problem Statement and Objectives
Teachers often hold student data in spreadsheets but lack a simple way to query it,
check its quality and estimate who is at risk. This project exposes a REST API that lets
users access, clean-check and analyse student performance data.

Objectives:
- Build a RESTful API with FastAPI.
- Implement data science custom actions (statistics, outlier detection, correlation, prediction).
- Explore the auto-generated OpenAPI specification and test via Swagger UI.
- Manage code and documentation on GitHub.

## Dataset Description
`data/students.csv` is a **synthetic** dataset of 40 students (no confidential data).

| Column | Description |
|---|---|
| student_id | Unique id |
| study_hours_per_week | Weekly self-study hours (0–60) |
| attendance_percent | Attendance (0–100) |
| previous_score | Previous exam score (0–100) |
| final_score | Final exam score (0–100) |

It deliberately contains one missing value (student 22) and one outlier (student 8,
final_score = 3.0) so the data-quality actions have something to find.

## Installation and Execution
```bash
git clone https://github.com/<your-username>/Lab03-FastAPI-DataScience.git
cd Lab03-FastAPI-DataScience
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```
Open:
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
- OpenAPI spec: http://127.0.0.1:8000/openapi.json

Regenerate the spec file with `python export_openapi.py`.

## API Endpoints
| Method | Path | Purpose |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/students?limit=&min_score=` | List/filter students |
| GET | `/students/{student_id}` | One student (404 if missing) |
| GET | `/actions/statistics?column=` | **Custom action 1:** descriptive statistics |
| GET | `/actions/data-quality` | **Custom action 2:** missing values per column |
| GET | `/actions/outliers?column=&factor=` | **Custom action 3:** IQR outlier detection |
| GET | `/actions/correlation` | **Custom action 4:** correlation with final score |
| POST | `/actions/predict` | **Custom action 5:** predict final score and grade |

## Sample Inputs and Outputs
**GET /actions/statistics?column=final_score**
```json
{"column":"final_score","count":40,"mean":53.68,"median":53.7,"std":11.75,
 "min":3.0,"max":71.7,"q1":50.3,"q3":60.125,"skewness":-1.94}
```
**GET /actions/outliers** → 1 outlier (student 8), bounds 35.56 to 74.86.

**POST /actions/predict**
```json
{"study_hours_per_week": 8, "attendance_percent": 90, "previous_score": 70}
```
Response:
```json
{"predicted_final_score":65.32,"predicted_grade":"D","class_percentile":84.6,"status":"Pass"}
```
**Error handling examples**
- `GET /students/999` → `404 Student not found.`
- `GET /actions/outliers?column=bad` → `400 Invalid column ...`
- POST with `attendance_percent: 190` → `422` validation error.

Screenshots of these tests are in `screenshots/`.

## Results and Learning Outcomes
- Built a validated, documented API with 8 endpoints.
- Learned how Pydantic and `Query` constraints give automatic validation.
- Saw how FastAPI generates an OpenAPI spec directly from code.
- Applied IQR outlier detection and least-squares regression inside an API.
- Practised Git workflow with incremental commits.
