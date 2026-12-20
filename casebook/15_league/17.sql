-- Task: Find each team's total points in descending order then by club name
-- Columns: ["team","points"]
-- Order: required
-- Sample: [["Blues",8],["Gold",5],["Olives",5],["Reds",3]]
-- Extended: [["Gold",11],["Blues",8],["Olives",6],["Reds",4]]

WITH results AS (
    SELECT home AS team, hg - ag AS d
    FROM games
    UNION ALL SELECT away, ag - hg
    FROM games
)
SELECT team, sum(CASE WHEN d > 0 THEN 3 WHEN d = 0 THEN 1 ELSE 0 END) AS points
FROM results
GROUP BY team
ORDER BY points DESC, team;
