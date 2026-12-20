-- Task: Find team pay spreads for teams with at least two members
-- Columns: ["team","spread"]
-- Order: any
-- Sample: [["API",40],["Data",5]]
-- Extended: [["API",40],["Data",5],["Ops",12]]

SELECT team, max(pay)-min(pay) AS spread
FROM staff
GROUP BY team
HAVING count(*) >= 2;
