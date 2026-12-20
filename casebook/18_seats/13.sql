-- Task: Find the maximum revenue possible at full occupancy
-- Columns: ["full_value"]
-- Order: any
-- Sample: [[2400]]
-- Extended: [[3600]]

SELECT sum(price) AS full_value
FROM seats;
