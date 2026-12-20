-- Task: Return the busiest posting day with ties
-- Columns: ["day","n"]
-- Order: any
-- Sample: [[2,3]]
-- Extended: [[2,3]]

WITH counts AS (
    SELECT day, count(*) AS n
    FROM moves
    GROUP BY day
)
SELECT day, n
FROM counts
WHERE n = (
    SELECT max(n)
    FROM counts
);
