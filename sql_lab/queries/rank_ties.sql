-- Rank all orders by value while preserving ties and gaps.
-- Expected: [[1,3],[2,6],[3,2],[4,5],[5,7],[6,1],[7,3]]

SELECT id,RANK() OVER(ORDER BY amount DESC) FROM orders ORDER BY id;
