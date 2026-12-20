-- Extra records for a second test of each query.

INSERT INTO applications VALUES
    (7, 'Ash', 'QA', 'referral', 10),
    (8, 'Bee', 'ML', 'campus', 11);

INSERT INTO events VALUES
    (11, 7, 'screen', 11),
    (12, 5, 'offer', 12),
    (13, 7, 'interview', 14),
    (14, 7, 'offer', 16),
    (15, 7, 'accept', 18),
    (16, 8, 'reject', 19);
