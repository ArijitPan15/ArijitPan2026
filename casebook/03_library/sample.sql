-- Library circulation
-- Each book ID identifies one physical copy. Day counts start at 1. Look at the catalogue as of day 50.

PRAGMA foreign_keys = ON;

CREATE TABLE books (
    id INTEGER PRIMARY KEY,
    title TEXT,
    genre TEXT
);

INSERT INTO books VALUES
    (1, 'Tides', 'fiction'),
    (2, 'Maps', 'travel'),
    (3, 'Forest', 'nature'),
    (4, 'Rocks', 'nature'),
    (5, 'Atlas', 'travel');

CREATE TABLE loans (
    id INTEGER PRIMARY KEY,
    book INTEGER REFERENCES books(id),
    reader TEXT,
    start INTEGER,
    due INTEGER,
    returned INTEGER
);

INSERT INTO loans VALUES
    (1, 1, 'Di', 1, 12, 14),
    (2, 2, 'Ren', 2, 12, 10),
    (3, 1, 'Ren', 16, 30, 30),
    (4, 3, 'Di', 20, 35, NULL),
    (5, 1, 'Di', 31, 43, NULL),
    (6, 4, 'Max', 35, 49, 45),
    (7, 2, 'Joy', 42, 56, NULL);
