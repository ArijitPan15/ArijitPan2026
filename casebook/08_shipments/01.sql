-- Task: Show parcels heavier than a kilogram
-- Columns: ["id"]
-- Order: any
-- Sample: [[3]]
-- Extended: [[3],[6]]

SELECT id
FROM parcels
WHERE grams > 1000;
