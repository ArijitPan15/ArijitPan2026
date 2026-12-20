-- Music playback
-- Each play records elapsed seconds, including skips. Tracks are complete when elapsed seconds reach their length.

PRAGMA foreign_keys = ON;

CREATE TABLE tracks (
    id INTEGER PRIMARY KEY,
    artist TEXT,
    song TEXT,
    length INTEGER
);

INSERT INTO tracks VALUES
    (1, 'Ace', 'Low', 150),
    (2, 'Gia', 'Blue', 220),
    (3, 'Ace', 'Tide', 200),
    (4, 'Jun', 'Glow', 180),
    (5, 'Gia', 'Moon', 165);

CREATE TABLE plays (
    id INTEGER PRIMARY KEY,
    listener TEXT,
    track INTEGER REFERENCES tracks(id),
    day INTEGER,
    seconds INTEGER
);

INSERT INTO plays VALUES
    (1, 'B', 1, 1, 150),
    (2, 'B', 2, 1, 15),
    (3, 'D', 2, 1, 220),
    (4, 'A', 1, 2, 75),
    (5, 'D', 1, 2, 150),
    (6, 'B', 1, 2, 145),
    (7, 'A', 3, 3, 200),
    (8, 'B', 4, 3, 0),
    (9, 'D', 3, 4, 120),
    (10, 'D', 2, 4, 220);
