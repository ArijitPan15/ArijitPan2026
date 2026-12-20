-- Task: Compute the time between an offer and its acceptance per accepted application
-- Columns: ["app","days"]
-- Order: any
-- Sample: [[1,3]]
-- Extended: [[1,3],[7,2]]

SELECT o.app, a.day - o.day AS days
FROM events o
JOIN events a ON a.app = o.app
WHERE o.stage = 'offer' AND a.stage = 'accept';
