-- Task: Find plays reaching at least half but less than the entire track
-- Columns: ["id"]
-- Order: any
-- Sample: [[4],[6],[9]]
-- Extended: [[4],[6],[9],[14]]

SELECT p.id
FROM plays p
JOIN tracks t ON t.id = track
WHERE seconds * 2 >= length
  AND seconds < length;
