-- Task: Compute total away points by away club
-- Columns: ["away","points"]
-- Order: any
-- Sample: [["Blues",5],["Gold",1],["Olives",0],["Reds",0]]
-- Extended: [["Blues",5],["Gold",4],["Olives",1],["Reds",0]]

SELECT away, sum(CASE WHEN ag > hg THEN 3 WHEN ag = hg THEN 1 ELSE 0 END) AS points
FROM games
GROUP BY away;
