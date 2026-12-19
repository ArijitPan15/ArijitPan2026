-- Return the two most expensive orders with stable tie breaking.
-- Expected: [[6,200],[3,120]]

SELECT id, amount FROM orders ORDER BY amount DESC, id LIMIT 2;
