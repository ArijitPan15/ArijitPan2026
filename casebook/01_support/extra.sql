-- Extra records for a second test of each query.

INSERT INTO agents VALUES
    (5, 'Kim', 'Ops'),
    (6, 'Lia', 'API');

INSERT INTO tickets VALUES
    (9, 5, 'high', 50, 64, 67),
    (10, NULL, 'low', 56, NULL, NULL),
    (11, 4, 'high', 62, 72, NULL);
