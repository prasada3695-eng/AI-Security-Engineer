# Python AI ML Technical Assignment
Python 3.11 recommended. Install dependencies: `pip install -r requirements.txt`.

## Assignment 1
- `python assignment_1/books_api.py` fetches Open Library data and upserts SQLite records.
- Start a local sample API with `python -m http.server 8000 --directory assignment_1`, then in another terminal run `python assignment_1/student_scores.py`. Sample mean is 83.33. The provided student data is synthetic because no external student endpoint was supplied.
- `python assignment_1/csv_to_database.py` imports sample users into SQLite.
- [Database code](assignment_1/database.sql): relational schema, constraints, CTE and window functions. Run with SQLite CLI: `sqlite3 analytics.db < assignment_1/database.sql`.
- [Python code example](assignment_3/app.py): document chatbot prototype.

## Assignment 2
[Written answers](assignment_2/AI_ML_LLM_Answers.md). Confirm self-assessment before submitting.

## Assignment 3
[Project and three-line explanation](assignment_3/README.md).

## Validation and publication
The Python files are syntax checked; CSV and SQL examples are locally tested. Live external API and chatbot integration require network access, dependencies and an API key and have not been verified. Upload this repository to your GitHub account to obtain public links. Do not commit credentials. These are new examples, not verified historical work.
