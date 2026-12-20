-- Task: List listener and track pairs with two or more completed plays
-- Columns: ["listener","track"]
-- Order: any
-- Sample: [["D",2]]
-- Extended: [["D",2]]

SELECT listener, track
FROM plays
JOIN tracks ON track = tracks.id
WHERE seconds >= length
GROUP BY listener, track
HAVING count(*) >= 2;
