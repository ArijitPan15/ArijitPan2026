-- Find orders above the overall average amount.
-- Expected: [[3],[6]]

SELECT id FROM orders WHERE amount > (SELECT AVG(amount) FROM orders) ORDER BY id;
