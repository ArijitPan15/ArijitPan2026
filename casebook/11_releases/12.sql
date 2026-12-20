-- Task: Find failed production attempts with time to next success or rollback, null if unresolved
-- Columns: ["id","recovery"]
-- Order: any
-- Sample: [[5,1],[7,5]]
-- Extended: [[5,1],[7,5],[12,null]]

SELECT f.id, (
    SELECT min(hour)
    FROM deploys d
    WHERE d.service = f.service AND d.hour > f.hour AND d.env = 'prod' AND d.outcome <> 'fail'
)-f.hour AS recovery
FROM deploys f
WHERE f.env = 'prod' AND f.outcome = 'fail';
