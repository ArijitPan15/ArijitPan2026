-- Task: Show the earliest home victory per winning home club
-- Columns: ["home","first_win"]
-- Order: any
-- Sample: [["Blues",4],["Gold",7],["Olives",1],["Reds",3]]
-- Extended: [["Blues",4],["Gold",7],["Olives",1],["Reds",3]]

SELECT home, min(id) AS first_win
FROM games
WHERE hg > ag
GROUP BY home;
