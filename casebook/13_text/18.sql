-- Task: Choose the earliest joined record per lowercase non-null handle, breaking ties by ID
-- Columns: ["id"]
-- Order: any
-- Sample: [[6],[5],[3],[1]]
-- Extended: [[6],[5],[3],[8],[7],[1]]

WITH r AS (
    SELECT id, row_number() OVER (PARTITION BY lower(handle) ORDER BY joined, id) AS rn
    FROM contacts
    WHERE handle IS NOT NULL
)
SELECT id
FROM r
WHERE rn = 1;
