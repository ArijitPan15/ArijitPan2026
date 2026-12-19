-- Classify each order value using an explicit threshold.
-- Expected: [[1,"high"],[2,"standard"],[3,"high"],[4,"standard"],[5,"standard"],[6,"high"],[7,"high"]]

SELECT id, CASE WHEN amount >= 100 THEN 'high' ELSE 'standard' END FROM orders ORDER BY id;
