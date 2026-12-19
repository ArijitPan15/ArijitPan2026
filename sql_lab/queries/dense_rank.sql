-- Rank order values without gaps for equal values.
-- Expected: [[1,3],[2,5],[3,2],[4,4],[5,6],[6,1],[7,3]]

SELECT id,DENSE_RANK() OVER(ORDER BY amount DESC) FROM orders ORDER BY id;
