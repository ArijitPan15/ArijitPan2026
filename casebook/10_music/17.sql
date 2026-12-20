-- Task: Find the artist with most listening seconds per listener including ties
-- Columns: ["listener","artist"]
-- Order: any
-- Sample: [["A","Ace"],["B","Ace"],["D","Gia"]]
-- Extended: [["A","Ace"],["B","Ace"],["D","Gia"]]

WITH scores AS (
    SELECT listener, artist, rank() OVER (PARTITION BY listener ORDER BY sum(seconds) DESC) AS pos
    FROM plays
    JOIN tracks ON tracks.id = track
    GROUP BY listener, artist
)
SELECT listener, artist
FROM scores
WHERE pos = 1;
