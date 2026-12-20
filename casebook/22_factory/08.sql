-- Task: Calculate the total number of good units across all batches
-- Columns: ["good"]
-- Order: any
-- Sample: [[348]]
-- Extended: [[465]]

SELECT (
    SELECT sum(units)
    FROM batches
)-count(*) AS good
FROM (
    SELECT DISTINCT batch, unit
    FROM faults
);
