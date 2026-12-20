-- Task: List teams that conceded no goals in at least one fixture
-- Columns: ["team"]
-- Order: any
-- Sample: [["Gold"],["Olives"]]
-- Extended: [["Gold"],["Olives"]]

SELECT home AS team
FROM games
WHERE ag = 0
UNION
SELECT away
FROM games
WHERE hg = 0;
