-- Task: Report match totals by home win, draw or away win
-- Columns: ["result","games"]
-- Order: any
-- Sample: [["away",1],["draw",3],["home",4]]
-- Extended: [["away",2],["draw",4],["home",5]]

SELECT CASE WHEN hg > ag THEN 'home' WHEN hg = ag THEN 'draw' ELSE 'away' END AS result, count(*) AS games
FROM games
GROUP BY result;
