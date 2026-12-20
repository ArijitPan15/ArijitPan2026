-- Task: Show production attempts per service excluding rollbacks
-- Columns: ["service","attempts"]
-- Order: any
-- Sample: [["api",3],["web",3]]
-- Extended: [["api",4],["jobs",1],["web",3]]

SELECT service, count(*) AS attempts
FROM deploys
WHERE env = 'prod' AND outcome <> 'rollback'
GROUP BY service;
