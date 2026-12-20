-- Task: Show the first production success hour per service
-- Columns: ["service","first_live"]
-- Order: any
-- Sample: [["api",3],["web",5]]
-- Extended: [["api",3],["jobs",18],["web",5]]

SELECT service, min(hour) AS first_live
FROM deploys
WHERE env = 'prod' AND outcome = 'ok'
GROUP BY service;
