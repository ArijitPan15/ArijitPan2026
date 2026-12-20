-- Task: Identify requests above twice the mean latency of successful 2xx calls
-- Columns: ["id"]
-- Order: any
-- Sample: [[4],[7]]
-- Extended: [[4],[7],[11]]

SELECT id
FROM requests
WHERE ms > 2 * (
    SELECT avg(ms)
    FROM requests
    WHERE status / 100 = 2
);
