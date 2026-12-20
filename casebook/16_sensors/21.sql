-- Task: Return wet spells as consecutive rainy hour ranges per site
-- Columns: ["site","first_hour","last_hour"]
-- Order: any
-- Sample: [["Bay",0,1],["Bay",5,5],["Hill",1,2],["Hill",5,5]]
-- Extended: [["Bay",0,1],["Bay",5,6],["Hill",1,2],["Hill",5,5],["Lake",5,5]]

WITH wet AS (
    SELECT site, hour, hour - row_number() OVER (PARTITION BY site ORDER BY hour) AS grp
    FROM readings
    WHERE rain > 0
)
SELECT site, min(hour) AS first_hour, max(hour) AS last_hour
FROM wet
GROUP BY site, grp;
