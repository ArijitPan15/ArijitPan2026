-- Task: Show cumulative units produced on each line by batch ID
-- Columns: ["id","total"]
-- Order: required
-- Sample: [[1,50],[2,100],[3,125],[4,40],[5,190]]
-- Extended: [[1,50],[2,100],[3,125],[4,40],[5,190],[6,80],[7,205]]

SELECT id, sum(units) OVER (PARTITION BY line ORDER BY id) AS total
FROM batches
ORDER BY id;
