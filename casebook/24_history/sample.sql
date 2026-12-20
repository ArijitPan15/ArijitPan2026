-- Historical pricing
-- An effective price applies from its start day until a later price takes effect for that SKU. A sale before the first price has an unknown value.

PRAGMA foreign_keys = ON;

CREATE TABLE prices (
    id INTEGER PRIMARY KEY,
    sku TEXT,
    since INTEGER,
    price INTEGER
);

INSERT INTO prices VALUES
    (1, 'X', 1, 50),
    (2, 'Y', 2, 80),
    (3, 'X', 4, 55),
    (4, 'Z', 5, 100),
    (5, 'Y', 6, 75),
    (6, 'X', 7, 45),
    (7, 'Y', 8, 75),
    (8, 'Z', 9, 120);

CREATE TABLE sales (
    id INTEGER PRIMARY KEY,
    sku TEXT,
    day INTEGER,
    qty INTEGER
);

INSERT INTO sales VALUES
    (1, 'X', 1, 2),
    (2, 'Y', 1, 1),
    (3, 'Y', 3, 2),
    (4, 'X', 4, 4),
    (5, 'Z', 6, 1),
    (6, 'X', 8, 2),
    (7, 'Z', 9, 3),
    (8, 'Y', 9, 1);
