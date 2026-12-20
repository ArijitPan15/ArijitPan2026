-- Task: Show each price row's exclusive end day, null if current
-- Columns: ["id","until_day"]
-- Order: any
-- Sample: [[1,4],[3,7],[6,null],[2,6],[5,8],[7,null],[4,9],[8,null]]
-- Extended: [[10,null],[1,4],[3,7],[6,10],[9,null],[2,6],[5,8],[7,12],[11,null],[4,9],[8,null]]

SELECT id, lead(since) OVER (PARTITION BY sku ORDER BY since) AS until_day
FROM prices;
