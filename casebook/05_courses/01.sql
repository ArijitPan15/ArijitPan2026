-- Task: Show passing SQL attempts in descending score order then by ID
-- Columns: ["id","points"]
-- Order: required
-- Sample: [[6,91],[10,78],[4,74],[3,60]]
-- Extended: [[11,100],[6,91],[10,78],[4,74],[3,60]]

SELECT id, points
FROM attempts
WHERE topic = 'SQL' AND points >= 60
ORDER BY points DESC, id;
