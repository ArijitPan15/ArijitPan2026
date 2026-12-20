-- Task: Find the longest confirmed stay with ties
-- Columns: ["id"]
-- Order: any
-- Sample: [[5]]
-- Extended: [[5]]

SELECT id
FROM stays
WHERE cancelled = 0
  AND departure - arrival = (
    SELECT max(departure - arrival)
    FROM stays
    WHERE cancelled = 0
);
