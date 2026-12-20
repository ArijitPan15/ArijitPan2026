-- Task: Compute overall goal difference per team
-- Columns: ["team","gd"]
-- Order: any
-- Sample: [["Blues",3],["Gold",1],["Olives",1],["Reds",-5]]
-- Extended: [["Blues",2],["Gold",5],["Olives",-2],["Reds",-5]]

SELECT team, sum(delta) AS gd
FROM (
    SELECT home AS team, hg - ag AS delta
    FROM games
    UNION ALL SELECT away, ag - hg
    FROM games
)
GROUP BY team;
