# Reflection (edit this in your own words before submitting)

**1. Why did you select this application?**
I chose student performance analysis because it is data I understand as a student, and it
fits several lab ideas at once: descriptive statistics, outlier detection and prediction.

**2. How does your API address a data science problem?**
It lets a user query a dataset, check its quality (missing values, outliers), see which
factors relate to final scores, and get a predicted score for a new student, all over HTTP.

**3. What custom actions did you implement?**
Descriptive statistics, missing-value report, IQR outlier detection, correlation analysis,
and a POST linear-regression prediction (NumPy least squares) returning grade, percentile
and pass/at-risk status.

**4. What is the significance of the OpenAPI specification?**
It is a machine-readable contract of the API (paths, parameters, schemas, responses). It
drives Swagger UI and ReDoc, lets other developers or tools generate clients, and keeps
documentation in sync with the code.

**5. What challenges did you encounter, and how did you resolve them?**
- NaN values broke JSON output for one student; I converted NaN to None.
- Invalid column names crashed the stats action; I added a validation helper returning 400.
- Folder creation/path errors while setting up data; I used `pathlib` for reliable paths.
(Replace or add your own real challenges.)

**6. What improvements would you make in the future?**
Upload your own CSV via POST, use scikit-learn models with train/test evaluation, add
authentication, unit tests with pytest, and a Docker container.
