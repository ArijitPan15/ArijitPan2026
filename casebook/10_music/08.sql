-- Task: Count listeners who played at least 30 seconds by artist
-- Columns: ["artist","audience"]
-- Order: any
-- Sample: [["Ace",3],["Gia",1],["Jun",0]]
-- Extended: [["Ace",3],["Dev",2],["Gia",2],["Jun",0]]

SELECT artist, count(DISTINCT listener) AS audience
FROM tracks
LEFT JOIN plays ON tracks.id = track
  AND seconds >= 30
GROUP BY artist;
