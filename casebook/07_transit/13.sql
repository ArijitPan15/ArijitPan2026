-- Task: List trips active at minute 460, excluding completed rides
-- Columns: ["id"]
-- Order: any
-- Sample: [[3]]
-- Extended: [[3]]

SELECT id
FROM trips
WHERE start <= 460 AND stop > 460;
