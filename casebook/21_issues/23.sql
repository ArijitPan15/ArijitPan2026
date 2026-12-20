-- Task: Find pairs of issues sharing at least two labels with smaller issue ID first
-- Columns: ["first","second"]
-- Order: any
-- Sample: [[1,3],[3,7]]
-- Extended: [[1,3],[3,7],[3,11]]

SELECT a.issue AS first, b.issue AS second
FROM tags a
JOIN tags b ON a.label = b.label
  AND a.issue < b.issue
GROUP BY a.issue, b.issue
HAVING count(*) >= 2;
