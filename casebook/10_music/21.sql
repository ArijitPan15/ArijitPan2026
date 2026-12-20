-- Task: Find the first play after switching artists per listener, using play ID order
-- Columns: ["listener","first_switch"]
-- Order: any
-- Sample: [["B",2],["D",5]]
-- Extended: [["A",12],["B",2],["D",5]]

WITH history AS (
    SELECT listener, p.id, artist, lag(artist) OVER (PARTITION BY listener ORDER BY p.id) AS prior
    FROM plays p
    JOIN tracks t ON track = t.id
)
SELECT listener, min(id) AS first_switch
FROM history
WHERE artist <> prior
GROUP BY listener;
