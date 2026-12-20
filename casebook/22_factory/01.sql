-- Task: Calculate output per line in units
-- Columns: ["line","volume"]
-- Order: any
-- Sample: [["L1",125],["L2",190],["L3",40]]
-- Extended: [["L1",205],["L2",190],["L3",80]]

SELECT line, sum(units) AS volume
FROM batches
GROUP BY line;
