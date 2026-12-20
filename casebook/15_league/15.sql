-- Task: Count fixtures played by each team
-- Columns: ["team","played"]
-- Order: any
-- Sample: [["Blues",4],["Gold",4],["Olives",4],["Reds",4]]
-- Extended: [["Blues",5],["Gold",6],["Olives",6],["Reds",5]]

SELECT team, count(*) AS played
FROM (
    SELECT home AS team
    FROM games
    UNION ALL SELECT away
    FROM games
)
GROUP BY team;
