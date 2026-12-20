-- Product experiments
-- Every member belongs to one variant. Events occur after assignment. Only buy events carry a positive order value. Event day is relative to assignment.

PRAGMA foreign_keys = ON;

CREATE TABLE members (
    id INTEGER PRIMARY KEY,
    variant TEXT,
    device TEXT
);

INSERT INTO members VALUES
    (1, 'A', 'phone'),
    (2, 'A', 'desktop'),
    (3, 'A', 'phone'),
    (4, 'B', 'phone'),
    (5, 'B', 'desktop'),
    (6, 'B', 'desktop'),
    (7, 'A', 'desktop'),
    (8, 'B', 'phone');

CREATE TABLE actions (
    id INTEGER PRIMARY KEY,
    member INTEGER REFERENCES members(id),
    event TEXT,
    day INTEGER,
    amount INTEGER
);

INSERT INTO actions VALUES
    (1, 1, 'view', 0, 0),
    (2, 1, 'cart', 1, 0),
    (3, 1, 'buy', 1, 50),
    (4, 2, 'view', 0, 0),
    (5, 4, 'view', 0, 0),
    (6, 4, 'cart', 0, 0),
    (7, 4, 'buy', 0, 80),
    (8, 4, 'buy', 2, 30),
    (9, 5, 'view', 1, 0),
    (10, 5, 'cart', 2, 0),
    (11, 6, 'view', 0, 0),
    (12, 6, 'buy', 4, 70),
    (13, 7, 'view', 0, 0),
    (14, 7, 'cart', 1, 0);
