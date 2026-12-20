-- Task: Return the longest period between consecutive price entries across all SKUs
-- Columns: ["longest"]
-- Order: any
-- Sample: [[4]]
-- Extended: [[4]]

SELECT max(gap) AS longest
FROM (
    SELECT since - lag(since) OVER (PARTITION BY sku ORDER BY since) AS gap
    FROM prices
);
