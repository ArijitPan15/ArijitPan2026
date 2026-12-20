-- Recruitment pipeline
-- Submission and stage times use day numbers. Applications may skip stages. Events show completed steps and are ordered by ID.

PRAGMA foreign_keys = ON;

CREATE TABLE applications (
    id INTEGER PRIMARY KEY,
    person TEXT,
    role TEXT,
    source TEXT,
    applied INTEGER
);

INSERT INTO applications VALUES
    (1, 'Jia', 'API', 'campus', 1),
    (2, 'Omi', 'ML', 'web', 1),
    (3, 'Jia', 'ML', 'campus', 2),
    (4, 'Ren', 'API', 'web', 3),
    (5, 'Jay', 'API', 'referral', 5),
    (6, 'Bea', 'QA', 'web', 7);

CREATE TABLE events (
    id INTEGER PRIMARY KEY,
    app INTEGER REFERENCES applications(id),
    stage TEXT,
    day INTEGER
);

INSERT INTO events VALUES
    (1, 1, 'screen', 2),
    (2, 2, 'screen', 3),
    (3, 1, 'interview', 4),
    (4, 2, 'reject', 4),
    (5, 4, 'interview', 6),
    (6, 1, 'offer', 7),
    (7, 5, 'screen', 7),
    (8, 4, 'reject', 8),
    (9, 5, 'interview', 9),
    (10, 1, 'accept', 10);
