-- Reporting structure
-- Staff have one manager except the root. Pay uses fictional monthly units. All manager chains lead to the root.

PRAGMA foreign_keys = ON;

CREATE TABLE staff (
    id INTEGER PRIMARY KEY,
    name TEXT,
    boss INTEGER REFERENCES staff(id),
    team TEXT,
    pay INTEGER
);

INSERT INTO staff VALUES
    (1, 'Maya', NULL, 'Core', 95),
    (2, 'Kai', 1, 'API', 80),
    (3, 'Paz', 1, 'Data', 75),
    (4, 'Mia', 2, 'API', 51),
    (5, 'Ian', 2, 'API', 56),
    (6, 'Ben', 3, 'Data', 80),
    (7, 'Lila', 4, 'API', 40),
    (8, 'Rae', 3, 'Ops', 51);
