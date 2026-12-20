-- Task: Find operators who deployed into both environments
-- Columns: ["operator"]
-- Order: any
-- Sample: [["Bo"],["Ren"]]
-- Extended: [["Bo"],["Ren"]]

SELECT operator
FROM deploys
GROUP BY operator
HAVING count(DISTINCT env) = 2;
