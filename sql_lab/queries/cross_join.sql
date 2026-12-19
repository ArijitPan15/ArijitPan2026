-- Generate a two-by-two combinations table for fixture products and customers.
-- Expected: [["Ada","Pen"],["Ada","Book"],["Ben","Pen"],["Ben","Book"]]

SELECT c.name,p.name FROM customers c CROSS JOIN products p WHERE c.id<=2 AND p.id<=2 ORDER BY c.id,p.id;
