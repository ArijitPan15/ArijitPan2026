-- Task: List requests after a gap above six seconds for that client
-- Columns: ["id","gap"]
-- Order: any
-- Sample: [[6,9],[9,23],[7,12],[8,7]]
-- Extended: [[6,9],[9,23],[12,18],[7,12],[8,7],[11,16]]

WITH gaps AS (
    SELECT id, sec - lag(sec) OVER (PARTITION BY client ORDER BY sec) AS gap
    FROM requests
)
SELECT id, gap
FROM gaps
WHERE gap > 6;
