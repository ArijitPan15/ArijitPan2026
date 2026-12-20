-- Task: Find undefeated home teams
-- Columns: ["home"]
-- Order: any
-- Sample: [["Blues"],["Gold"],["Olives"]]
-- Extended: [["Gold"],["Olives"]]

SELECT home
FROM games
GROUP BY home
HAVING min(hg - ag) >= 0;
