CREATE TABLE students (
    id SERIAL PRIMARY KEY,
    uid VARCHAR(100),
    subject VARCHAR(50) CHECK (subject IN ('comp', 'english', 'history')),
    marks INT CHECK (marks BETWEEN 20 AND 90)
);

INSERT INTO students (uid, subject, marks)
SELECT
    'Student_' || i,
    (ARRAY['comp', 'english', 'history'])[floor(random()*3 + 1)],
    floor(random() * 71 + 20)::int  -- random number between 20 and 90
FROM generate_series(1, 50) AS s(i);
