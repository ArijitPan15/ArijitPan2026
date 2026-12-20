-- Extra records for a second test of each query.

INSERT INTO books VALUES
    (6, 'Islands', 'travel'),
    (7, 'Clouds', 'nature');

INSERT INTO loans VALUES
    (8, 6, 'Max', 11, 25, 20),
    (9, 7, 'Ren', 16, 31, NULL),
    (11, 5, 'Di', 42, 59, NULL),
    (10, 4, 'Joy', 46, 60, NULL);
