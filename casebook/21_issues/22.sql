-- Task: Find tagged issues where all labels also occur on some other issue
-- Columns: ["issue"]
-- Order: any
-- Sample: [[1],[2],[3],[5],[7]]
-- Extended: [[1],[2],[3],[4],[5],[7],[8],[9],[10],[11]]

SELECT issue
FROM tags
GROUP BY issue
HAVING sum(label IN (
    SELECT label
    FROM tags
    GROUP BY label
    HAVING count(*) = 1
)) = 0;
