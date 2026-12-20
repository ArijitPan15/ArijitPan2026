-- Task: Find operators with failures on more than one service
-- Columns: ["operator"]
-- Order: any
-- Sample: [["Jo"]]
-- Extended: [["Jo"]]

SELECT operator
FROM deploys
WHERE outcome = 'fail'
GROUP BY operator
HAVING count(DISTINCT service) > 1;
