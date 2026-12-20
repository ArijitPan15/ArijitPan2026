-- Task: Return matches where both teams scored
-- Columns: ["id"]
-- Order: any
-- Sample: [[2],[3],[4],[6],[8]]
-- Extended: [[2],[3],[4],[6],[8],[10]]

SELECT id
FROM games
WHERE min(hg, ag) > 0;
