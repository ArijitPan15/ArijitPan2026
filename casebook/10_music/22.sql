-- Task: Find the most played song by elapsed seconds for each day, keeping ties
-- Columns: ["day","track"]
-- Order: any
-- Sample: [[1,2],[2,1],[3,3],[4,2]]
-- Extended: [[1,2],[2,1],[3,3],[4,2],[5,2],[6,6]]

WITH totals AS (
    SELECT day, track, sum(seconds) AS elapsed
    FROM plays
    GROUP BY day, track
)
SELECT day, track
FROM totals a
WHERE elapsed = (
    SELECT max(elapsed)
    FROM totals
    WHERE day = a.day
);
