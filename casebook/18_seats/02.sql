-- Task: Find free edge seats at positions 1 and 6
-- Columns: ["id"]
-- Order: any
-- Sample: [[6],[7]]
-- Extended: [[6],[7],[18]]

SELECT id
FROM seats
WHERE customer IS NULL AND pos IN (1, 6);
