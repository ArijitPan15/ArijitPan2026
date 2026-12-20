-- Task: Find fault types occurring in more than one batch on the same line
-- Columns: ["line","code"]
-- Order: any
-- Sample: [["L2","scratch"]]
-- Extended: [["L1","dent"],["L2","scratch"],["L3","stain"]]

SELECT line, code
FROM batches
JOIN faults ON batch = batches.id
GROUP BY line, code
HAVING count(DISTINCT batch) > 1;
