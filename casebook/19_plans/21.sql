-- Task: Calculate net monthly fee change at every subscription boundary
-- Columns: ["m","net"]
-- Order: any
-- Sample: [[1,200],[2,230],[3,-100],[4,150],[5,100],[6,370],[7,-350]]
-- Extended: [[1,200],[2,230],[3,130],[4,150],[5,100],[6,370],[7,-580],[8,390]]

WITH changes AS (
    SELECT start AS m, fee AS delta
    FROM subs
    UNION ALL SELECT finish, -fee
    FROM subs
    WHERE finish IS NOT NULL
)
SELECT m, sum(delta) AS net
FROM changes
GROUP BY m;
