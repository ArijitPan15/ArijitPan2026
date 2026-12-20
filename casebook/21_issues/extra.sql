-- Extra records for a second test of each query.

INSERT INTO issues VALUES
    (9, 'docs', 15, 17),
    (10, 'api', 21, NULL),
    (11, 'db', 23, 29);

INSERT INTO tags VALUES
    (13, 9, 'docs'),
    (14, 10, 'bug'),
    (15, 10, 'help'),
    (16, 11, 'urgent'),
    (17, 11, 'regression');
