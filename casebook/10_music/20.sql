-- Task: Count listeners returning on the day after their first play
-- Columns: ["retained"]
-- Order: any
-- Sample: [[3]]
-- Extended: [[3]]

SELECT count(DISTINCT listener) AS retained
FROM plays p
WHERE day = (
    SELECT min(day) + 1
    FROM plays
    WHERE listener = p.listener
);
