-- Calculate chronological cumulative paid order value.
-- Expected: [[1,100],[2,160],[4,240],[6,440],[7,540]]

SELECT id,SUM(amount) OVER(ORDER BY placed,id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) FROM orders WHERE status='paid' ORDER BY placed,id;
