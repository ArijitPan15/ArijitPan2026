-- Task: Show the application and day of each offer
-- Columns: ["app","day"]
-- Order: any
-- Sample: [[1,7]]
-- Extended: [[1,7],[5,12],[7,16]]

SELECT app, day
FROM events
WHERE stage = 'offer';
