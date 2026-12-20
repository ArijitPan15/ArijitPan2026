-- Task: List books borrowed by Ren but never by Di
-- Columns: ["book"]
-- Order: any
-- Sample: [[2]]
-- Extended: [[2],[7]]

SELECT book
FROM loans
WHERE reader = 'Ren'
EXCEPT
SELECT book
FROM loans
WHERE reader = 'Di';
