-- Task: Rank participants by the sum of their topic bests, without gaps
-- Columns: ["student","total","place"]
-- Order: any
-- Sample: [[3,173,1],[1,170,2],[2,102,3],[4,58,4]]
-- Extended: [[6,200,1],[3,173,2],[1,170,3],[2,125,4],[4,61,5],[7,50,6]]

WITH best AS (
    SELECT student, topic, max(points) AS mark
    FROM attempts
    GROUP BY student, topic
)
SELECT student, sum(mark) AS total, dense_rank() OVER (ORDER BY sum(mark) DESC) AS place
FROM best
GROUP BY student;
