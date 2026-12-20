-- Task: Count parcels at each current tracking stage, using new for unscanned parcels
-- Columns: ["stage","parcels"]
-- Order: any
-- Sample: [["delivered",3],["failed",1],["new",1]]
-- Extended: [["delivered",5],["failed",1],["new",1]]

WITH latest AS (
    SELECT coalesce((
        SELECT event
        FROM scans
        WHERE parcel = p.id ORDER BY hour DESC
        LIMIT 1
    ), 'new') AS stage
    FROM parcels p
)
SELECT stage, count(*) AS parcels
FROM latest
GROUP BY stage;
