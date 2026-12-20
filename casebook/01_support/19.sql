-- Task: Rank answered tickets by response time within priority, keeping ties
-- Columns: ["id","place"]
-- Order: any
-- Sample: [[6,1],[1,2],[3,3],[8,1],[2,2],[7,3]]
-- Extended: [[6,1],[1,2],[11,3],[9,4],[3,5],[8,1],[2,2],[7,3]]

SELECT id, rank() OVER (PARTITION BY priority ORDER BY reply - opened) AS place
FROM tickets
WHERE reply IS NOT NULL;
