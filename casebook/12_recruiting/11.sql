-- Task: Find applications with an interview and no recorded outcome yet
-- Columns: ["app"]
-- Order: any
-- Sample: [[5]]
-- Extended: []

SELECT app
FROM events
WHERE stage = 'interview'
EXCEPT
SELECT app
FROM events
WHERE stage IN ('reject', 'offer', 'accept');
