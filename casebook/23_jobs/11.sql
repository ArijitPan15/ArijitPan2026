-- Task: Compute retry delay from previous failure until resubmission for each retry
-- Columns: ["id","backoff"]
-- Order: any
-- Sample: [[3,1],[6,1]]
-- Extended: [[11,1],[3,1],[6,1]]

WITH attempts AS (
    SELECT id, queued, lag(ended) OVER (PARTITION BY task ORDER BY id) AS last_end
    FROM jobs
)
SELECT id, queued - last_end AS backoff
FROM attempts
WHERE last_end IS NOT NULL;
