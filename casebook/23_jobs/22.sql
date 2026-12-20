-- Task: Number attempts within each task in submission order
-- Columns: ["id","attempt"]
-- Order: any
-- Sample: [[5,1],[7,1],[9,1],[1,1],[3,2],[8,1],[2,1],[4,1],[6,2]]
-- Extended: [[10,1],[11,2],[5,1],[12,1],[7,1],[9,1],[1,1],[3,2],[8,1],[2,1],[4,1],[6,2]]

SELECT id, row_number() OVER (PARTITION BY task ORDER BY queued, id) AS attempt
FROM jobs;
