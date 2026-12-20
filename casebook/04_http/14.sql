-- Task: Find the first successful request after each server error on the same path, or null
-- Columns: ["id","recovered_at"]
-- Order: any
-- Sample: [[4,14],[7,33]]
-- Extended: [[4,14],[7,33],[11,null]]

SELECT a.id, (
    SELECT min(sec)
    FROM requests b
    WHERE a.path = b.path AND b.sec > a.sec AND b.status / 100 = 2
) AS recovered_at
FROM requests a
WHERE status >= 500;
