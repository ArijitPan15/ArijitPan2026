-- Task: Count fixtures with at least three goals
-- Columns: ["fixtures"]
-- Order: any
-- Sample: [[4]]
-- Extended: [[6]]

SELECT count(*) AS fixtures
FROM games
WHERE hg + ag >= 3;
