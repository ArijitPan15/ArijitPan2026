-- Monthly subscriptions
-- Billing periods use whole month numbers. Membership starts in the first month and stops before the end month. Null means still subscribed at month 8.

PRAGMA foreign_keys = ON;

CREATE TABLE subs (
    id INTEGER PRIMARY KEY,
    account TEXT,
    tier TEXT,
    start INTEGER,
    finish INTEGER,
    fee INTEGER
);

INSERT INTO subs VALUES
    (1, 'Ash', 'basic', 1, 4, 100),
    (2, 'Uma', 'plus', 2, NULL, 230),
    (3, 'Wei', 'basic', 1, 3, 100),
    (4, 'Ash', 'plus', 4, NULL, 250),
    (5, 'Bo', 'basic', 5, 7, 100),
    (6, 'Tom', 'plus', 6, 7, 250),
    (7, 'Wei', 'basic', 6, NULL, 120);
