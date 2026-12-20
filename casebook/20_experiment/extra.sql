-- Extra records for a second test of each query.

INSERT INTO members VALUES
    (9, 'B', 'phone'),
    (10, 'A', 'phone');

INSERT INTO actions VALUES
    (15, 9, 'view', 0, 0),
    (16, 9, 'buy', 1, 20),
    (17, 10, 'view', 1, 0),
    (18, 10, 'buy', 6, 110),
    (19, 5, 'buy', 7, 90);
