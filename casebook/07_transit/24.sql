-- Task: Find peak simultaneous journeys using the boarding times as candidates
-- Columns: ["peak"]
-- Order: any
-- Sample: [[2]]
-- Extended: [[3]]

SELECT max(riders) AS peak
FROM (
    SELECT a.start, count(DISTINCT b.id) AS riders
    FROM trips a
    JOIN trips b ON a.start >= b.start AND a.start < b.stop
    GROUP BY a.start
);
