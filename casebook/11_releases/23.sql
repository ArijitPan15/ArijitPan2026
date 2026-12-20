-- Task: Calculate the gap between the first and last production event per service
-- Columns: ["service","hours"]
-- Order: any
-- Sample: [["api",9],["web",10]]
-- Extended: [["api",16],["jobs",0],["web",10]]

SELECT service, max(hour)-min(hour) AS hours
FROM deploys
WHERE env = 'prod'
GROUP BY service;
