-- Task: Show all services tied for the most production failures
-- Columns: ["service"]
-- Order: any
-- Sample: [["api"],["web"]]
-- Extended: [["api"]]

WITH f AS (
    SELECT service, count(*) AS n
    FROM deploys
    WHERE env = 'prod' AND outcome = 'fail'
    GROUP BY service
)
SELECT service
FROM f
WHERE n = (
    SELECT max(n)
    FROM f
);
