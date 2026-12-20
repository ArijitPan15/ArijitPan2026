-- HTTP request logs
-- Each request has a unique arrival second. Duration is in milliseconds and size is the response body in bytes.

PRAGMA foreign_keys = ON;

CREATE TABLE requests (
    id INTEGER PRIMARY KEY,
    sec INTEGER,
    verb TEXT,
    path TEXT,
    status INTEGER,
    ms INTEGER,
    bytes INTEGER,
    client TEXT
);

INSERT INTO requests VALUES
    (1, 1, 'GET', '/books', 200, 40, 400, 'm'),
    (2, 4, 'POST', '/books', 201, 110, 60, 'w'),
    (3, 7, 'GET', '/books', 304, 12, 0, 'm'),
    (4, 8, 'GET', '/users', 503, 700, 120, 'w'),
    (5, 14, 'GET', '/users', 200, 80, 530, 'w'),
    (6, 16, 'GET', '/books/4', 404, 30, 75, 'm'),
    (7, 26, 'POST', '/books', 500, 620, 100, 'w'),
    (8, 33, 'GET', '/books', 200, 170, 410, 'w'),
    (9, 39, 'GET', '/users', 200, 90, 540, 'm');
