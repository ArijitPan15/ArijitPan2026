-- Task: Show occupancy percentage on night 5 to one decimal
-- Columns: ["pct"]
-- Order: any
-- Sample: [[75.0]]
-- Extended: [[60.0]]

SELECT round(100.0 * count(DISTINCT room) / (
    SELECT count(*)
    FROM rooms
), 1) AS pct
FROM stays
WHERE cancelled = 0
  AND 5 BETWEEN arrival
  AND departure - 1;
