-- Task: Find listeners who played every Ace song for a positive duration
-- Columns: ["listener"]
-- Order: any
-- Sample: [["A"],["D"]]
-- Extended: [["A"],["D"]]

SELECT listener
FROM plays
JOIN tracks ON tracks.id = track
WHERE artist = 'Ace' AND seconds > 0
GROUP BY listener
HAVING count(DISTINCT track) = (
    SELECT count(*)
    FROM tracks
    WHERE artist = 'Ace'
);
