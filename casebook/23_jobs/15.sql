-- Task: Find jobs executing at second 13 with end time excluded
-- Columns: ["id"]
-- Order: any
-- Sample: [[2],[4]]
-- Extended: [[2],[4]]

SELECT id
FROM jobs
WHERE started <= 13 AND (ended IS NULL OR ended > 13);
