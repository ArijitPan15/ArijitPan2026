-- Task: Find the most frequent labels including ties
-- Columns: ["label"]
-- Order: any
-- Sample: [["bug"]]
-- Extended: [["bug"]]

WITH counts AS (
    SELECT label, count(*) AS n
    FROM tags
    GROUP BY label
)
SELECT label
FROM counts
WHERE n = (
    SELECT max(n)
    FROM counts
);
