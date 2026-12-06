# Stud Trac — Student Assessment Prototype

A Flask-based academic prototype exploring student and teacher workflows for multiple-choice assessments. The existing implementation renders role-specific screens, general details, a question-entry form and a report placeholder.

## Implementation

- Python and Flask route requests to HTML templates.
- HTML and CSS define login, student, teacher and assessment interfaces.
- The MCQ and dashboard templates are retained as prototype assets; they are not currently exposed as Flask routes.

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Open http://127.0.0.1:5000. Run the route smoke tests with `python -m unittest discover -s tests -v` from an environment with Flask installed.

## Scope and limitations

This is a user-interface prototype, not a production assessment platform. Authentication, persistent storage, question submission, grading and reporting are not implemented. Some templates contain incomplete forms or navigation, and external stylesheets require internet access. No real student records should be entered. The original source has been cleaned of bundled virtual environments; debug mode is disabled and selected stylesheet paths corrected. Browser behavior and dependency installation remain unverified.

## Publication review

Confirm authorship, external template and asset permissions, and any academic restrictions before public release. No new license is asserted.
