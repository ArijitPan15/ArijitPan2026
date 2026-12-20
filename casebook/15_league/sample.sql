-- Football results
-- Each row is a completed fixture. Wins award three points and draws award one point per side. The match ID determines play order.

PRAGMA foreign_keys = ON;

CREATE TABLE games (
    id INTEGER PRIMARY KEY,
    home TEXT,
    away TEXT,
    hg INTEGER,
    ag INTEGER
);

INSERT INTO games VALUES
    (1, 'Olives', 'Reds', 2, 0),
    (2, 'Gold', 'Blues', 1, 1),
    (3, 'Reds', 'Gold', 2, 1),
    (4, 'Blues', 'Olives', 3, 2),
    (5, 'Olives', 'Gold', 0, 0),
    (6, 'Reds', 'Blues', 1, 3),
    (7, 'Gold', 'Reds', 2, 0),
    (8, 'Olives', 'Blues', 2, 2);
