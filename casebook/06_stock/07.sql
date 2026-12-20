-- Task: Compute total on-hand value
-- Columns: ["value"]
-- Order: any
-- Sample: [[720]]
-- Extended: [[550]]

SELECT sum(units * cost) AS value
FROM moves
JOIN items ON item = items.id;
