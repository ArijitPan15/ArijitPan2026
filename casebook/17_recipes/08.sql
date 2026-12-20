-- Task: Compute total pantry value in rupees to two decimals
-- Columns: ["value"]
-- Order: any
-- Sample: [[157.1]]
-- Extended: [[170.3]]

SELECT round(sum(stock * price) / 1000.0, 2) AS value
FROM pantry;
