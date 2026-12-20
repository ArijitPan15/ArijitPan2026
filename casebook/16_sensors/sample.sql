-- Weather stations
-- Each station reports at most once per hour. Temperatures are whole degrees Celsius. A null value indicates a failed temperature reading.

PRAGMA foreign_keys = ON;

CREATE TABLE readings (
    id INTEGER PRIMARY KEY,
    site TEXT,
    hour INTEGER,
    temp INTEGER,
    rain INTEGER
);

INSERT INTO readings VALUES
    (1, 'Hill', 0, 12, 0),
    (2, 'Bay', 0, 15, 1),
    (3, 'Hill', 1, 14, 2),
    (4, 'Bay', 1, NULL, 3),
    (5, 'Hill', 2, 15, 4),
    (6, 'Bay', 3, 25, 0),
    (7, 'Hill', 4, 8, 0),
    (8, 'Bay', 4, 26, 0),
    (9, 'Hill', 5, NULL, 1),
    (10, 'Bay', 5, 21, 2);
