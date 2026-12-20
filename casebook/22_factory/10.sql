-- Task: Find lines affected by dents
-- Columns: ["line"]
-- Order: any
-- Sample: [["L1"],["L3"],["L2"]]
-- Extended: [["L1"],["L3"],["L2"]]

SELECT DISTINCT line
FROM batches
JOIN faults ON batch = batches.id
WHERE code = 'dent';
