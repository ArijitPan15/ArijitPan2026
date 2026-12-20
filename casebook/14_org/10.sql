-- Task: Find teams containing employees from multiple reporting lines, ignoring null managers
-- Columns: ["team"]
-- Order: any
-- Sample: [["API"],["Data"]]
-- Extended: [["API"],["Data"],["Ops"]]

SELECT team
FROM staff
GROUP BY team
HAVING count(DISTINCT boss) > 1;
