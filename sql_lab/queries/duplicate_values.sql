-- Detect repeated order amounts using grouped counts.
-- Expected: [[100,2]]

SELECT amount,COUNT(*) FROM orders GROUP BY amount HAVING COUNT(*)>1 ORDER BY amount;
