-- Task: Find each assigned agent's most recent ticket with ID as tie breaker
-- Columns: ["owner","id"]
-- Order: any
-- Sample: [[1,8],[2,6],[3,7]]
-- Extended: [[1,8],[2,6],[3,7],[4,11],[5,9]]

WITH numbered AS (
    SELECT owner, id, row_number() OVER (PARTITION BY owner ORDER BY opened DESC, id DESC) AS rn
    FROM tickets
    WHERE owner IS NOT NULL
)
SELECT owner, id
FROM numbered
WHERE rn = 1;
