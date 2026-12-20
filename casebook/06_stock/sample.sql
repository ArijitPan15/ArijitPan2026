-- Warehouse inventory
-- Stock starts at zero. Signed movement units are positive on receipt and negative on dispatch. IDs follow posting order.

PRAGMA foreign_keys = ON;

CREATE TABLE items (
    id INTEGER PRIMARY KEY,
    code TEXT,
    minimum INTEGER,
    cost INTEGER
);

INSERT INTO items VALUES
    (1, 'Pen', 10, 5),
    (2, 'Ink', 5, 80),
    (3, 'Pad', 8, 20),
    (4, 'Box', 4, 25);

CREATE TABLE moves (
    id INTEGER PRIMARY KEY,
    item INTEGER REFERENCES items(id),
    day INTEGER,
    units INTEGER
);

INSERT INTO moves VALUES
    (1, 1, 1, 50),
    (2, 2, 1, 6),
    (3, 3, 2, 12),
    (4, 1, 2, -20),
    (5, 2, 2, -4),
    (6, 1, 4, -25),
    (7, 2, 5, 3),
    (8, 3, 5, -1),
    (9, 1, 6, 15);
