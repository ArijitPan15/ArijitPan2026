-- Task: Find dry observations below 15 degrees
-- Columns: ["id"]
-- Order: any
-- Sample: [[1],[7]]
-- Extended: [[1],[7],[11]]

SELECT id
FROM readings
WHERE rain = 0 AND temp < 15;
