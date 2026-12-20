-- Task: Show each listener's first play ID per artist
-- Columns: ["listener","artist","first_play"]
-- Order: any
-- Sample: [["A","Ace",4],["B","Ace",1],["B","Gia",2],["B","Jun",8],["D","Ace",5],["D","Gia",3]]
-- Extended: [["A","Ace",4],["A","Gia",13],["A","Jun",12],["B","Ace",1],["B","Dev",11],["B","Gia",2],["B","Jun",8],["D","Ace",5],["D","Dev",14],["D","Gia",3]]

SELECT listener, artist, min(plays.id) AS first_play
FROM plays
JOIN tracks ON track = tracks.id
GROUP BY listener, artist;
