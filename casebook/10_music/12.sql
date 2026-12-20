-- Task: List songs whose mean play is less than 80 percent of their length
-- Columns: ["song"]
-- Order: any
-- Sample: [["Blue"],["Glow"]]
-- Extended: [["Blue"],["Glow"]]

SELECT song
FROM tracks
JOIN plays ON tracks.id = track
GROUP BY track, length
HAVING avg(seconds) < 0.8 * length;
