-- Find customer names beginning with C.
-- Expected: [["Chitra"]]

SELECT name FROM customers WHERE name LIKE 'C%' ORDER BY name;
