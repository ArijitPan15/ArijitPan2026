-- Group paid order value by year-month.
-- Expected: [["2026-01",160],["2026-02",380]]

SELECT substr(placed,1,7),SUM(amount) FROM orders WHERE status='paid' GROUP BY substr(placed,1,7) ORDER BY 1;
