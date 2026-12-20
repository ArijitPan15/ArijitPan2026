-- Task: Identify teams winning both at home and on the road
-- Columns: ["team"]
-- Order: any
-- Sample: [["Blues"]]
-- Extended: [["Blues"],["Gold"]]

SELECT home AS team
FROM games
WHERE hg > ag
INTERSECT
SELECT away
FROM games
WHERE ag > hg;
