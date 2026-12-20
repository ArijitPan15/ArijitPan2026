-- Task: Find the highest queue depth immediately after all enqueues and starts at any single second
-- Columns: ["peak"]
-- Order: any
-- Sample: [[2]]
-- Extended: [[4]]

SELECT max(depth) AS peak
FROM (
    SELECT t.queued, count(DISTINCT j.id) AS depth
    FROM jobs t
    JOIN jobs j ON j.queued <= t.queued AND (j.started IS NULL OR j.started > t.queued)
    GROUP BY t.queued
);
