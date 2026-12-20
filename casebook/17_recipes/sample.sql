-- Recipe planning
-- Ingredient quantities are whole grams for one batch. Prices are rupees per kilogram. Stock is available independently for each recipe estimate.

PRAGMA foreign_keys = ON;

CREATE TABLE pantry (
    id INTEGER PRIMARY KEY,
    ingredient TEXT,
    stock INTEGER,
    price INTEGER
);

INSERT INTO pantry VALUES
    (1, 'Rice', 900, 80),
    (2, 'Beans', 400, 120),
    (3, 'Salt', 80, 20),
    (4, 'Milk', 200, 60),
    (5, 'Oil', 50, 200),
    (6, 'Corn', 150, 90);

CREATE TABLE mix (
    id INTEGER PRIMARY KEY,
    dish TEXT,
    item INTEGER REFERENCES pantry(id),
    grams INTEGER
);

INSERT INTO mix VALUES
    (1, 'Bowl', 1, 250),
    (2, 'Bowl', 2, 200),
    (3, 'Bowl', 3, 5),
    (4, 'Soup', 2, 150),
    (5, 'Soup', 3, 6),
    (6, 'Soup', 5, 25),
    (7, 'Pudding', 1, 120),
    (8, 'Pudding', 4, 300),
    (9, 'Pilaf', 1, 350),
    (10, 'Pilaf', 5, 20),
    (11, 'Pilaf', 3, 8);
