-- Task: Identify units with more than one fault by batch and unit
-- Columns: ["batch","unit"]
-- Order: any
-- Sample: [[1,3],[5,42]]
-- Extended: [[1,3],[5,42],[7,18]]

SELECT batch, unit
FROM faults
GROUP BY batch, unit
HAVING count(*) > 1;
