-- Task: Count labels per issue including untagged issues
-- Columns: ["id","labels"]
-- Order: any
-- Sample: [[1,2],[2,2],[3,3],[4,1],[5,1],[6,0],[7,2],[8,1]]
-- Extended: [[1,2],[2,2],[3,3],[4,1],[5,1],[6,0],[7,2],[8,1],[9,1],[10,2],[11,2]]

SELECT i.id, count(label) AS labels
FROM issues i
LEFT JOIN tags ON issue = i.id
GROUP BY i.id;
