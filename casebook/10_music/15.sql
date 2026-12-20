-- Task: Find songs completed by B but never completed by A
-- Columns: ["song"]
-- Order: any
-- Sample: [["Low"]]
-- Extended: [["Echo"],["Low"]]

SELECT song
FROM tracks
JOIN plays ON tracks.id = track
WHERE listener = 'B'
  AND seconds >= length
EXCEPT
SELECT song
FROM tracks
JOIN plays ON tracks.id = track
WHERE listener = 'A' AND seconds >= length;
