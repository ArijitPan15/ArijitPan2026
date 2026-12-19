-- Replace absent city values with a readable label.
-- Expected: [["Dev","Unknown"]]

SELECT name, COALESCE(city, 'Unknown') FROM customers WHERE city IS NULL;
