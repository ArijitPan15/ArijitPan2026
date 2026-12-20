-- Support desk queues
-- Times are minutes after opening. A null owner means unassigned. A null finish means still open.

PRAGMA foreign_keys = ON;

CREATE TABLE agents (
    id INTEGER PRIMARY KEY,
    name TEXT,
    team TEXT
);

INSERT INTO agents VALUES
    (1, 'Nia', 'API'),
    (2, 'Ravi', 'API'),
    (3, 'Uma', 'Web'),
    (4, 'Leo', 'Web');

CREATE TABLE tickets (
    id INTEGER PRIMARY KEY,
    owner INTEGER REFERENCES agents(id),
    priority TEXT,
    opened INTEGER,
    reply INTEGER,
    finish INTEGER
);

INSERT INTO tickets VALUES
    (1, 1, 'high', 0, 6, 33),
    (2, 3, 'low', 10, 20, 40),
    (3, 1, 'high', 12, 30, NULL),
    (4, 2, 'low', 15, NULL, NULL),
    (5, NULL, 'high', 20, NULL, NULL),
    (6, 2, 'high', 24, 26, 30),
    (7, 3, 'low', 28, 45, 80),
    (8, 1, 'low', 41, 50, NULL);
