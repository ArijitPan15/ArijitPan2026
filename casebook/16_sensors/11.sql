-- Task: Find hours with a reading from every station including failed readings
-- Columns: ["hour"]
-- Order: any
-- Sample: [[0],[1],[4],[5]]
-- Extended: [[5]]

SELECT hour
FROM readings
GROUP BY hour
HAVING count(DISTINCT site) = (
    SELECT count(DISTINCT site)
    FROM readings
);
