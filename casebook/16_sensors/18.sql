-- Task: Identify internal gaps by site with the first and last missing hour
-- Columns: ["site","start_gap","end_gap"]
-- Order: any
-- Sample: [["Bay",2,2],["Hill",3,3]]
-- Extended: [["Bay",2,2],["Hill",3,3],["Lake",4,4]]

WITH t AS (
    SELECT site, hour, lag(hour) OVER (PARTITION BY site ORDER BY hour) AS prior
    FROM readings
)
SELECT site, prior + 1 AS start_gap, hour - 1 AS end_gap
FROM t
WHERE hour - prior > 1;
