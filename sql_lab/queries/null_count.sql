-- Demonstrate the difference between COUNT(*) and COUNT(column).
-- Expected: [[5,4]]

SELECT COUNT(*),COUNT(city) FROM customers;
