-- Task: Count completed plays per played track
-- Columns: ["song","complete"]
-- Order: any
-- Sample: [["Low",2],["Blue",2],["Tide",1],["Glow",0]]
-- Extended: [["Low",2],["Blue",3],["Tide",1],["Glow",0],["Echo",1]]

SELECT song, sum(seconds >= length) AS complete
FROM plays
JOIN tracks ON track = tracks.id
GROUP BY track;
