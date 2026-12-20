-- Task: Return the largest numeric version attempted per service
-- Columns: ["service","newest"]
-- Order: any
-- Sample: [["api",2],["web",4]]
-- Extended: [["api",3],["jobs",2],["web",4]]

SELECT service, max(cast(substr(version, 2) AS integer)) AS newest
FROM deploys
GROUP BY service;
