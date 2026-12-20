-- Task: Show total goals scored by each team at home
-- Columns: ["home","goals"]
-- Order: any
-- Sample: [["Blues",3],["Gold",3],["Olives",4],["Reds",3]]
-- Extended: [["Blues",3],["Gold",6],["Olives",4],["Reds",5]]

SELECT home, sum(hg) AS goals
FROM games
GROUP BY home;
