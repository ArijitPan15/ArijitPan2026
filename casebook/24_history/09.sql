-- Task: Calculate price changes relative to the preceding listing, null for each first entry
-- Columns: ["id","change"]
-- Order: any
-- Sample: [[1,null],[3,5],[6,-10],[2,null],[5,-5],[7,0],[4,null],[8,20]]
-- Extended: [[10,null],[1,null],[3,5],[6,-10],[9,15],[2,null],[5,-5],[7,0],[11,15],[4,null],[8,20]]

SELECT id, price - lag(price) OVER (PARTITION BY sku ORDER BY since) AS change
FROM prices;
