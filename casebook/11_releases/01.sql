-- Task: List production failures by hour
-- Columns: ["hour","service"]
-- Order: required
-- Sample: [[7,"api"],[10,"web"]]
-- Extended: [[7,"api"],[10,"web"],[19,"api"]]

SELECT hour, service
FROM deploys
WHERE env = 'prod' AND outcome = 'fail'
ORDER BY hour;
