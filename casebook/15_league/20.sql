-- Task: Find clubs with a goal in every match they played
-- Columns: ["team"]
-- Order: any
-- Sample: [["Blues"]]
-- Extended: []

SELECT team
FROM (
    SELECT home AS team, hg AS scored
    FROM games
    UNION ALL SELECT away, ag
    FROM games
)
GROUP BY team
HAVING min(scored) > 0;
