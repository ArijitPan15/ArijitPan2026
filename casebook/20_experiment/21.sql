-- Task: Find incremental conversion in percentage points for B minus A to two decimals
-- Columns: ["lift"]
-- Order: any
-- Sample: [[25.0]]
-- Extended: [[40.0]]

WITH v AS (
    SELECT variant, avg(id IN (
        SELECT member
        FROM actions
        WHERE event = 'buy'
    )) AS rate
    FROM members
    GROUP BY variant
)
SELECT round(100 * (max(CASE WHEN variant = 'B' THEN rate END)-max(CASE WHEN variant = 'A' THEN rate END)), 2) AS lift
FROM v;
