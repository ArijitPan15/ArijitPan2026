-- Task: Display song length in minutes and two-digit seconds
-- Columns: ["song","duration"]
-- Order: any
-- Sample: [["Low","2:30"],["Blue","3:40"],["Tide","3:20"],["Glow","3:00"],["Moon","2:45"]]
-- Extended: [["Low","2:30"],["Blue","3:40"],["Tide","3:20"],["Glow","3:00"],["Moon","2:45"],["Echo","3:20"]]

SELECT song, printf('%d:%02d', length / 60, length % 60) AS duration
FROM tracks;
