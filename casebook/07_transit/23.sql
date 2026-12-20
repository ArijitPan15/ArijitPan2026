-- Task: Show trips whose fare increased from the preceding trip on that card
-- Columns: ["id","rise"]
-- Order: any
-- Sample: [[3,5],[7,5]]
-- Extended: [[3,5],[7,5]]

WITH f AS (
    SELECT id, fare - lag(fare) OVER (PARTITION BY card ORDER BY start) AS rise
    FROM trips
)
SELECT id, rise
FROM f
WHERE rise > 0;
