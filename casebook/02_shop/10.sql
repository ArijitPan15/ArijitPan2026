-- Task: Compute paid spend by buyer, highest first
-- Columns: ["buyer","spend"]
-- Order: required
-- Sample: [["Isha",650],["Dev",270]]
-- Extended: [["Jun",1040],["Isha",650],["Dev",270]]

SELECT buyer, sum(qty * price) AS spend
FROM lines
JOIN orders ON orders.id = basket
WHERE state = 'paid'
GROUP BY buyer
ORDER BY spend DESC, buyer;
