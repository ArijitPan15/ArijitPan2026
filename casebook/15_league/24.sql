-- Task: Return all match IDs with more goals than the season average
-- Columns: ["id"]
-- Order: any
-- Sample: [[3],[4],[6],[8]]
-- Extended: [[3],[4],[6],[8],[10],[11]]

SELECT id
FROM games
WHERE hg + ag > (
    SELECT avg(hg + ag)
    FROM games
);
