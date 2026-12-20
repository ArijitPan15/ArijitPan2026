-- Task: Identify units with both a stain and a dent
-- Columns: ["batch","unit"]
-- Order: any
-- Sample: [[1,3]]
-- Extended: [[1,3]]

SELECT batch, unit
FROM faults
WHERE code = 'dent'
INTERSECT
SELECT batch, unit
FROM faults
WHERE code = 'stain';
