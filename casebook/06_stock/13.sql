-- Task: Calculate cumulative balances by item in posting order
-- Columns: ["id","balance"]
-- Order: required
-- Sample: [[1,50],[2,6],[3,12],[4,30],[5,2],[6,5],[7,5],[8,11],[9,20]]
-- Extended: [[1,50],[2,6],[3,12],[4,30],[5,2],[6,5],[7,5],[8,11],[9,20],[10,12],[11,0],[12,6]]

SELECT id, sum(units) OVER (PARTITION BY item ORDER BY id) AS balance
FROM moves
ORDER BY id;
