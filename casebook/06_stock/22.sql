-- Task: Return the ending day and length of gaps longer than one day between active dates
-- Columns: ["day","gap"]
-- Order: any
-- Sample: [[4,2]]
-- Extended: [[4,2]]

WITH days AS (
    SELECT DISTINCT day
    FROM moves
), gaps AS (
    SELECT day, day - lag(day) OVER (ORDER BY day) AS gap
    FROM days
)
SELECT day, gap
FROM gaps
WHERE gap > 1;
