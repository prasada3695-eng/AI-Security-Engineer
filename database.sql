PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS students(id INTEGER PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS tests(id INTEGER PRIMARY KEY, title TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS scores(student_id INTEGER REFERENCES students(id), test_id INTEGER REFERENCES tests(id), score REAL NOT NULL CHECK(score BETWEEN 0 AND 100), PRIMARY KEY(student_id,test_id));
CREATE INDEX IF NOT EXISTS scores_test ON scores(test_id);
INSERT OR IGNORE INTO students VALUES (1,'Asha'),(2,'Ravi'),(3,'Neha');
INSERT OR IGNORE INTO tests VALUES (1,'Python'),(2,'SQL');
INSERT OR IGNORE INTO scores VALUES (1,1,85),(1,2,90),(2,1,72),(2,2,80),(3,1,93),(3,2,95);
WITH averages AS (SELECT student_id, AVG(score) AS avg_score FROM scores GROUP BY student_id)
SELECT s.name, ROUND(a.avg_score,2) AS average, DENSE_RANK() OVER (ORDER BY a.avg_score DESC) AS rank, ROUND(a.avg_score-AVG(a.avg_score) OVER (),2) AS difference_from_class FROM averages a JOIN students s ON s.id=a.student_id ORDER BY rank;
