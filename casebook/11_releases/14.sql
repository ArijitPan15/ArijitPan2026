-- Task: Compute the number of production releases per operator with no failed outcomes, omitting operators with failures
-- Columns: ["operator","releases"]
-- Order: any
-- Sample: [["Bo",1],["Ren",1]]
-- Extended: [["Bea",1],["Bo",1]]

SELECT operator, count(*) AS releases
FROM deploys
WHERE env = 'prod' AND outcome <> 'rollback'
GROUP BY operator
HAVING sum(outcome = 'fail') = 0;
