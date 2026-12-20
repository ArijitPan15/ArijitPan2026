-- Task: Show paid buyers of every SKU in basket 1
-- Columns: ["buyer"]
-- Order: any
-- Sample: [["Isha"]]
-- Extended: [["Isha"]]

SELECT buyer
FROM orders
JOIN lines ON orders.id = basket
WHERE state = 'paid' AND sku IN (
    SELECT sku
    FROM lines
    WHERE basket = 1
)
GROUP BY buyer
HAVING count(DISTINCT sku) = (
    SELECT count(DISTINCT sku)
    FROM lines
    WHERE basket = 1
);
