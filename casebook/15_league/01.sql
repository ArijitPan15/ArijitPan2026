-- Task: Find scoreless draws
-- Columns: ["id"]
-- Order: any
-- Sample: [[5]]
-- Extended: [[5]]

SELECT id
FROM games
WHERE hg + ag = 0;
