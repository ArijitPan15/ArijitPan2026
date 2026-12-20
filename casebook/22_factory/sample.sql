-- Quality control
-- Each batch comes from a single line. A unit can have multiple faults. A unit with any fault is rejected once. Unit numbers restart in each batch.

PRAGMA foreign_keys = ON;

CREATE TABLE batches (
    id INTEGER PRIMARY KEY,
    line TEXT,
    units INTEGER,
    minutes INTEGER
);

INSERT INTO batches VALUES
    (1, 'L1', 50, 55),
    (2, 'L2', 100, 80),
    (3, 'L1', 75, 60),
    (4, 'L3', 40, 45),
    (5, 'L2', 90, 70);

CREATE TABLE faults (
    id INTEGER PRIMARY KEY,
    batch INTEGER REFERENCES batches(id),
    unit INTEGER,
    code TEXT
);

INSERT INTO faults VALUES
    (1, 1, 3, 'dent'),
    (2, 1, 3, 'stain'),
    (3, 1, 8, 'dent'),
    (4, 2, 50, 'scratch'),
    (5, 4, 1, 'stain'),
    (6, 4, 2, 'stain'),
    (7, 4, 5, 'dent'),
    (8, 5, 42, 'scratch'),
    (9, 5, 42, 'dent');
