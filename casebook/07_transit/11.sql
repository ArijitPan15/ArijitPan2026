-- Task: Report the most common directed stop pair with ties
-- Columns: ["origin","dest","n"]
-- Order: any
-- Sample: [["Lake","Park",3]]
-- Extended: [["Park","Mill",4]]

WITH pairs AS (
    SELECT origin, dest, count(*) AS n
    FROM trips
    GROUP BY origin, dest
)
SELECT origin, dest, n
FROM pairs
WHERE n = (
    SELECT max(n)
    FROM pairs
);
