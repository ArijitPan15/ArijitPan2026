-- Task: Show unfinished attempts with assigned workers
-- Columns: ["id","worker"]
-- Order: any
-- Sample: [[6,"W1"],[8,"W2"]]
-- Extended: [[6,"W1"],[8,"W2"]]

SELECT id, worker
FROM jobs
WHERE started IS NOT NULL
  AND ended IS NULL;
