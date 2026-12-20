-- Task: Show the idle days between a copy's consecutive loans, null for its first
-- Columns: ["id","idle"]
-- Order: any
-- Sample: [[1,null],[3,2],[5,1],[2,null],[7,32],[4,null],[6,null]]
-- Extended: [[1,null],[3,2],[5,1],[2,null],[7,32],[4,null],[6,null],[10,1],[11,null],[8,null],[9,null]]

SELECT id, start - lag(returned) OVER (PARTITION BY book ORDER BY start) AS idle
FROM loans;
