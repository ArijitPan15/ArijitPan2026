-- Task: Show mean time to close for each label with completed issues to one decimal
-- Columns: ["label","days"]
-- Order: any
-- Sample: [["bug",8.5],["docs",5.0],["regression",12.0],["urgent",5.0],["ux",2.0]]
-- Extended: [["bug",8.5],["docs",3.5],["regression",9.0],["urgent",5.5],["ux",2.0]]

SELECT label, round(avg(closed - opened), 1) AS days
FROM tags
JOIN issues ON issues.id = issue
WHERE closed IS NOT NULL
GROUP BY label;
