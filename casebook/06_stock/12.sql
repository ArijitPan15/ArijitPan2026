-- Task: Find days with both receipts and dispatches
-- Columns: ["day"]
-- Order: any
-- Sample: [[2],[5]]
-- Extended: [[2],[5]]

SELECT day
FROM moves
GROUP BY day
HAVING max(units) > 0 AND min(units) < 0;
