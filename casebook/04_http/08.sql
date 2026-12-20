-- Task: Calculate server error percentage across all requests to two decimals
-- Columns: ["error_pct"]
-- Order: any
-- Sample: [[22.22]]
-- Extended: [[25.0]]

SELECT round(100.0 * avg(status >= 500), 2) AS error_pct
FROM requests;
