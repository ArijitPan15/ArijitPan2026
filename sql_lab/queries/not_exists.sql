-- Find products that have never appeared in an order item.
-- Expected: [["Eraser"]]

SELECT p.name FROM products p WHERE NOT EXISTS (SELECT 1 FROM items i WHERE i.product_id=p.id) ORDER BY p.id;
