-- Task: Count wins, draws and losses for each team
-- Columns: ["team","wins","draws","losses"]
-- Order: any
-- Sample: [["Blues",2,2,0],["Gold",1,2,1],["Olives",1,2,1],["Reds",1,0,3]]
-- Extended: [["Blues",2,2,1],["Gold",3,2,1],["Olives",1,3,2],["Reds",1,1,3]]

WITH r AS (
    SELECT home AS team, hg - ag AS diff
    FROM games
    UNION ALL SELECT away, ag - hg
    FROM games
)
SELECT team, sum(diff > 0) AS wins, sum(diff = 0) AS draws, sum(diff < 0) AS losses
FROM r
GROUP BY team;
