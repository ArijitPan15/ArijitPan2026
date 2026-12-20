-- Cinema seating
-- Seats have integer positions 1 to 6 per row. A null customer means a seat is free. Price is the listed price in rupees.

PRAGMA foreign_keys = ON;

CREATE TABLE seats (
    id INTEGER PRIMARY KEY,
    aisle TEXT,
    pos INTEGER,
    customer TEXT,
    price INTEGER
);

INSERT INTO seats VALUES
    (1, 'A', 1, 'Uma', 150),
    (2, 'A', 2, NULL, 150),
    (3, 'A', 3, NULL, 150),
    (4, 'A', 4, 'Max', 150),
    (5, 'A', 5, 'Max', 150),
    (6, 'A', 6, NULL, 150),
    (7, 'B', 1, NULL, 250),
    (8, 'B', 2, NULL, 250),
    (9, 'B', 3, NULL, 250),
    (10, 'B', 4, 'Jon', 250),
    (11, 'B', 5, NULL, 250),
    (12, 'B', 6, 'Uma', 250);
