-- Issue labels
-- Each tag can appear once per issue. An issue with no closed day is open. Take day 30 as the reporting date.

PRAGMA foreign_keys = ON;

CREATE TABLE issues (
    id INTEGER PRIMARY KEY,
    component TEXT,
    opened INTEGER,
    closed INTEGER
);

INSERT INTO issues VALUES
    (1, 'api', 1, 6),
    (2, 'ui', 2, NULL),
    (3, 'api', 4, NULL),
    (4, 'db', 5, 10),
    (5, 'ui', 6, 8),
    (6, 'db', 10, NULL),
    (7, 'api', 12, 24),
    (8, 'ui', 13, NULL);

CREATE TABLE tags (
    id INTEGER PRIMARY KEY,
    issue INTEGER REFERENCES issues(id),
    label TEXT
);

INSERT INTO tags VALUES
    (1, 1, 'bug'),
    (2, 1, 'urgent'),
    (3, 2, 'bug'),
    (4, 2, 'ux'),
    (5, 3, 'urgent'),
    (6, 3, 'bug'),
    (7, 3, 'regression'),
    (8, 4, 'docs'),
    (9, 5, 'ux'),
    (10, 7, 'bug'),
    (11, 7, 'regression'),
    (12, 8, 'help');
