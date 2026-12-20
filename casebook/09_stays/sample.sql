-- Hotel bookings
-- A booking occupies nights from arrival up to but excluding departure. Cancelled bookings occupy no nights. Rates are per room per night.

PRAGMA foreign_keys = ON;

CREATE TABLE rooms (
    id INTEGER PRIMARY KEY,
    kind TEXT,
    rate INTEGER,
    beds INTEGER
);

INSERT INTO rooms VALUES
    (1, 'twin', 900, 2),
    (2, 'twin', 950, 2),
    (3, 'suite', 1600, 4),
    (4, 'single', 600, 1);

CREATE TABLE stays (
    id INTEGER PRIMARY KEY,
    room INTEGER REFERENCES rooms(id),
    guest TEXT,
    arrival INTEGER,
    departure INTEGER,
    cancelled INTEGER
);

INSERT INTO stays VALUES
    (1, 1, 'Mira', 1, 4, 0),
    (2, 2, 'Alex', 2, 5, 1),
    (3, 1, 'Adi', 4, 7, 0),
    (4, 3, 'Alex', 3, 6, 0),
    (5, 2, 'Leo', 5, 9, 0),
    (6, 3, 'Mira', 8, 10, 0);
