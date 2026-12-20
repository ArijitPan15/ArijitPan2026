-- Task: Show score changes between attempts in the same topic, skipping first attempts
-- Columns: ["id","delta"]
-- Order: any
-- Sample: [[4,26],[10,-13],[9,3]]
-- Extended: [[4,26],[13,23],[10,-13],[9,3],[14,3]]

WITH changes AS (
    SELECT id, points - lag(points) OVER (PARTITION BY student, topic ORDER BY id) AS delta
    FROM attempts
)
SELECT id, delta
FROM changes
WHERE delta IS NOT NULL;
