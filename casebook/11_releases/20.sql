-- Task: List services with a production rollback but no test failure
-- Columns: ["service"]
-- Order: any
-- Sample: [["api"]]
-- Extended: [["api"]]

SELECT service
FROM deploys
WHERE outcome = 'rollback' AND env = 'prod'
EXCEPT
SELECT service
FROM deploys
WHERE env = 'test' AND outcome = 'fail';
