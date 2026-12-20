-- Task: Show cumulative goals scored by Blues after each of their matches in order
-- Columns: ["id","scored"]
-- Order: required
-- Sample: [[2,1],[4,4],[6,7],[8,9]]
-- Extended: [[2,1],[4,4],[6,7],[8,9],[9,9]]

SELECT id, sum(CASE WHEN home = 'Blues' THEN hg ELSE ag END) OVER (ORDER BY id) AS scored
FROM games
WHERE 'Blues' IN (home, away)
ORDER BY id;
