-- Calculate total recorded item quantity for each catalog product.
-- Expected: [["Pen",5],["Book",3],["Bag",3],["Eraser",0]]

SELECT p.name,COALESCE(SUM(i.quantity),0) FROM products p LEFT JOIN items i ON i.product_id=p.id GROUP BY p.id,p.name ORDER BY p.id;
