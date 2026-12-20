-- Background workers
-- The queue uses seconds from startup. Unstarted jobs have no worker. A running job has no finish time. Jobs sharing a task are retries.

PRAGMA foreign_keys = ON;

CREATE TABLE jobs (
    id INTEGER PRIMARY KEY,
    task TEXT,
    worker TEXT,
    queued INTEGER,
    started INTEGER,
    ended INTEGER,
    state TEXT
);

INSERT INTO jobs VALUES
    (1, 'mail', 'W1', 0, 1, 5, 'failed'),
    (2, 'report', 'W2', 0, 3, 15, 'done'),
    (3, 'mail', 'W1', 6, 8, 10, 'done'),
    (4, 'sync', 'W1', 9, 12, 23, 'failed'),
    (5, 'clean', 'W2', 18, 19, 24, 'done'),
    (6, 'sync', 'W1', 24, 26, NULL, 'running'),
    (7, 'export', NULL, 27, NULL, NULL, 'queued'),
    (8, 'print', 'W2', 26, 30, NULL, 'running'),
    (9, 'index', NULL, 32, NULL, NULL, 'queued');
