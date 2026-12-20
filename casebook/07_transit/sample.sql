-- Transit smart cards
-- Each trip uses one card. Stops are case sensitive. Times are minutes since midnight and fares are in rupees.

PRAGMA foreign_keys = ON;

CREATE TABLE trips (
    id INTEGER PRIMARY KEY,
    card TEXT,
    route TEXT,
    origin TEXT,
    dest TEXT,
    start INTEGER,
    stop INTEGER,
    fare INTEGER
);

INSERT INTO trips VALUES
    (1, 'A', 'Red', 'Park', 'Mill', 420, 440, 20),
    (2, 'B', 'Blue', 'Lake', 'Park', 425, 455, 35),
    (3, 'A', 'Blue', 'Mill', 'Lake', 450, 470, 25),
    (4, 'C', 'Red', 'Park', 'Lake', 470, 530, 40),
    (5, 'B', 'Red', 'Park', 'Mill', 500, 520, 20),
    (6, 'C', 'Blue', 'Lake', 'Park', 540, 560, 30),
    (7, 'A', 'Red', 'Lake', 'Park', 650, 680, 30),
    (8, 'B', 'Red', 'Mill', 'Park', 710, 730, 20);
