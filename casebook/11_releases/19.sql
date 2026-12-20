-- Task: Show cumulative failures in deployment order
-- Columns: ["id","failures"]
-- Order: required
-- Sample: [[1,0],[2,0],[3,0],[4,0],[5,1],[6,1],[7,2],[8,2],[9,2],[10,2]]
-- Extended: [[1,0],[2,0],[3,0],[4,0],[5,1],[6,1],[7,2],[8,2],[9,2],[10,2],[11,2],[12,3],[13,4]]

SELECT id, sum(outcome = 'fail') OVER (ORDER BY id) AS failures
FROM deploys
ORDER BY id;
