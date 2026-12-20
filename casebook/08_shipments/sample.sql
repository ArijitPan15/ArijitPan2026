-- Parcel tracking
-- Each scan time and delivery promise is an hour measured from the same starting point. A late parcel arrives after its promise.

PRAGMA foreign_keys = ON;

CREATE TABLE parcels (
    id INTEGER PRIMARY KEY,
    carrier TEXT,
    zone TEXT,
    promise INTEGER,
    grams INTEGER
);

INSERT INTO parcels VALUES
    (1, 'Bee', 'E', 24, 320),
    (2, 'Bee', 'W', 36, 800),
    (3, 'Ace', 'E', 24, 1200),
    (4, 'Ace', 'W', 48, 500),
    (5, 'Bee', 'E', 42, 100);

CREATE TABLE scans (
    id INTEGER PRIMARY KEY,
    parcel INTEGER REFERENCES parcels(id),
    hour INTEGER,
    event TEXT
);

INSERT INTO scans VALUES
    (1, 1, 1, 'pickup'),
    (2, 1, 8, 'hub'),
    (3, 1, 20, 'delivered'),
    (4, 2, 5, 'pickup'),
    (5, 2, 7, 'hub'),
    (6, 2, 10, 'hub'),
    (7, 2, 40, 'delivered'),
    (8, 3, 9, 'pickup'),
    (9, 3, 29, 'failed'),
    (10, 4, 16, 'pickup'),
    (11, 4, 30, 'delivered');
