-- Task: Find consecutive rides on one card with a same-stop transfer within 15 minutes
-- Columns: ["id","wait"]
-- Order: any
-- Sample: [[3,10],[6,10]]
-- Extended: [[3,10],[11,5],[6,10]]

WITH chain AS (
    SELECT id, origin, start, lag(dest) OVER (PARTITION BY card ORDER BY start) AS prev, lag(stop) OVER (PARTITION BY card ORDER BY start) AS ended
    FROM trips
)
SELECT id, start - ended AS wait
FROM chain
WHERE origin = prev
  AND start - ended BETWEEN 0
  AND 15;
