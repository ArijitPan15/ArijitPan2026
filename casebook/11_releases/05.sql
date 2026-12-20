-- Task: Compute the percentage of production attempts that failed excluding rollbacks to two decimals
-- Columns: ["failure_pct"]
-- Order: any
-- Sample: [[33.33]]
-- Extended: [[37.5]]

SELECT round(100.0 * avg(outcome = 'fail'), 2) AS failure_pct
FROM deploys
WHERE env = 'prod' AND outcome <> 'rollback';
