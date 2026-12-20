-- Task: Return each song's unplayed seconds across all its recorded starts
-- Columns: ["song","missed"]
-- Order: any
-- Sample: [["Low",80],["Blue",205],["Tide",80],["Glow",180]]
-- Extended: [["Low",80],["Blue",205],["Tide",80],["Glow",351],["Echo",55]]

SELECT song, sum(length - seconds) AS missed
FROM tracks
JOIN plays ON tracks.id = track
GROUP BY tracks.id;
