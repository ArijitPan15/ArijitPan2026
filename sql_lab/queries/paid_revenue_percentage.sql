-- Find the paid portion of recorded order value as a percentage.
-- Expected: [[77.14]]

SELECT ROUND(100.0*SUM(CASE WHEN status='paid' THEN amount ELSE 0 END)/SUM(amount),2) FROM orders;
