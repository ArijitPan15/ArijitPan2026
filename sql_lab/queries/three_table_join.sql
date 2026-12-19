-- Calculate quantity and product-catalog value per item-bearing order.
-- Expected: [[1,3,45],[2,2,50],[4,1,100],[6,3,30],[7,2,200]]

SELECT o.id,SUM(i.quantity), SUM(i.quantity*p.price) FROM orders o JOIN items i ON i.order_id=o.id JOIN products p ON p.id=i.product_id GROUP BY o.id ORDER BY o.id;
