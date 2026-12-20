-- Course assessments
-- Points run from 0 to 100. A passing attempt scores 60 or more. Attempt IDs increase with time.

PRAGMA foreign_keys = ON;

CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    cohort TEXT
);

INSERT INTO students VALUES
    (1, 'Lara', 'A'),
    (2, 'Jay', 'A'),
    (3, 'Nila', 'B'),
    (4, 'Omar', 'B'),
    (5, 'Ava', 'C');

CREATE TABLE attempts (
    id INTEGER PRIMARY KEY,
    student INTEGER REFERENCES students(id),
    topic TEXT,
    points INTEGER
);

INSERT INTO attempts VALUES
    (1, 1, 'SQL', 48),
    (2, 3, 'API', 82),
    (3, 2, 'SQL', 60),
    (4, 1, 'SQL', 74),
    (5, 4, 'API', 55),
    (6, 3, 'SQL', 91),
    (7, 1, 'API', 96),
    (8, 2, 'API', 42),
    (9, 4, 'API', 58),
    (10, 3, 'SQL', 78);
