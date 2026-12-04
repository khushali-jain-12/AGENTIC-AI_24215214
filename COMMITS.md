# Suggested 3+ commits (delete this file before final push if you like)
git init
git add .gitignore requirements.txt data/ && git commit -m "Add project setup, dataset and requirements"
git add main.py && git commit -m "Add FastAPI app with home, student endpoints and validation"
git add main.py && git commit -m "Add data science custom actions (stats, outliers, correlation, predict)"
git add export_openapi.py openapi.json screenshots/ && git commit -m "Export OpenAPI spec and add test screenshots"
git add README.md reflection.md && git commit -m "Add README and learning reflection"
git branch -M main
git remote add origin https://github.com/<your-username>/Lab03-FastAPI-DataScience.git
git push -u origin main
