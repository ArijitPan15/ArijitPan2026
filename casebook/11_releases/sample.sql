-- Software deployments
-- Time is in hours. The outcome is ok, fail or rollback. A rollback restores a previous version. IDs increase chronologically.

PRAGMA foreign_keys = ON;

CREATE TABLE deploys (
    id INTEGER PRIMARY KEY,
    service TEXT,
    env TEXT,
    version TEXT,
    hour INTEGER,
    outcome TEXT,
    operator TEXT
);

INSERT INTO deploys VALUES
    (1, 'api', 'test', 'v1', 1, 'ok', 'Bo'),
    (2, 'api', 'prod', 'v1', 3, 'ok', 'Bo'),
    (3, 'web', 'prod', 'v2', 5, 'ok', 'Jo'),
    (4, 'api', 'test', 'v2', 6, 'ok', 'Ren'),
    (5, 'api', 'prod', 'v2', 7, 'fail', 'Jo'),
    (6, 'api', 'prod', 'v1', 8, 'rollback', 'Bo'),
    (7, 'web', 'prod', 'v3', 10, 'fail', 'Jo'),
    (8, 'api', 'prod', 'v2', 12, 'ok', 'Ren'),
    (9, 'web', 'prod', 'v3', 15, 'ok', 'Jo'),
    (10, 'web', 'test', 'v4', 17, 'ok', 'Ren');
