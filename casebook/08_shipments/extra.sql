-- Extra records for a second test of each query.

INSERT INTO parcels VALUES
    (6, 'Sky', 'S', 60, 1600),
    (7, 'Ace', 'W', 54, 730);

INSERT INTO scans VALUES
    (12, 6, 30, 'pickup'),
    (13, 6, 48, 'delivered'),
    (14, 3, 45, 'delivered'),
    (15, 7, 44, 'pickup'),
    (16, 7, 57, 'failed');
