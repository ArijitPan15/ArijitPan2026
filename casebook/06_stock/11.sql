-- Task: Show daily net changes for each active item and day
-- Columns: ["day","item","net"]
-- Order: any
-- Sample: [[1,1,50],[1,2,6],[2,1,-20],[2,2,-4],[2,3,12],[4,1,-25],[5,2,3],[5,3,-1],[6,1,15]]
-- Extended: [[1,1,50],[1,2,6],[2,1,-20],[2,2,-4],[2,3,12],[4,1,-25],[5,2,3],[5,3,-1],[6,1,15],[7,5,12],[8,1,-14],[8,3,-11]]

SELECT day, item, sum(units) AS net
FROM moves
GROUP BY day, item;
