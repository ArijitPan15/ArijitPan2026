-- Extra records for a second test of each query.

INSERT INTO orders VALUES
    (7, 'Jun', 'paid'),
    (8, 'Isha', 'void'),
    (9, 'Ama', 'draft');

INSERT INTO lines VALUES
    (9, 7, 'tea', 1, 120),
    (10, 7, 'pot', 2, 460),
    (11, 8, 'bag', 2, 60),
    (12, 9, 'cup', 1, 30);
