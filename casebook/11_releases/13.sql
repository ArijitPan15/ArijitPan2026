-- Task: List services operated by at least two different people
-- Columns: ["service"]
-- Order: any
-- Sample: [["api"],["web"]]
-- Extended: [["api"],["jobs"],["web"]]

SELECT service
FROM deploys
GROUP BY service
HAVING count(DISTINCT operator) >= 2;
