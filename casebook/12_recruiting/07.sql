-- Task: Find interviews conducted without a previous screen
-- Columns: ["app"]
-- Order: any
-- Sample: [[4]]
-- Extended: [[4]]

SELECT app
FROM events e
WHERE stage = 'interview' AND NOT EXISTS (
    SELECT 1
    FROM events x
    WHERE x.app = e.app AND x.stage = 'screen' AND x.day < e.day
);
