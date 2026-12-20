-- Task: Count event transitions by ordered pair of event types
-- Columns: ["event","next_event","transitions"]
-- Order: any
-- Sample: [["hub","delivered",2],["hub","hub",1],["pickup","delivered",1],["pickup","failed",1],["pickup","hub",2]]
-- Extended: [["failed","delivered",1],["hub","delivered",2],["hub","hub",1],["pickup","delivered",2],["pickup","failed",2],["pickup","hub",2]]

WITH seq AS (
    SELECT event, lead(event) OVER (PARTITION BY parcel ORDER BY hour) AS next_event
    FROM scans
)
SELECT event, next_event, count(*) AS transitions
FROM seq
WHERE next_event IS NOT NULL
GROUP BY event, next_event;
