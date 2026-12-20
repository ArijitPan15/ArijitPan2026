-- Task: Find application IDs with a screen immediately followed by rejection
-- Columns: ["app"]
-- Order: any
-- Sample: [[2]]
-- Extended: [[2]]

WITH history AS (
    SELECT app, stage, lead(stage) OVER (PARTITION BY app ORDER BY id) AS next_step
    FROM events
)
SELECT app
FROM history
WHERE stage = 'screen' AND next_step = 'reject';
