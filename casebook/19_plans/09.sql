-- Task: Find returning accounts with an inactive gap and the gap in months
-- Columns: ["account","gap"]
-- Order: any
-- Sample: [["Wei",3]]
-- Extended: [["Bo",1],["Wei",3]]

WITH history AS (
    SELECT account, start - lag(finish) OVER (PARTITION BY account ORDER BY start) AS gap
    FROM subs
)
SELECT account, gap
FROM history
WHERE gap > 0;
