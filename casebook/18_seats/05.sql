-- Task: Report collected sales in rupees by customer
-- Columns: ["customer","paid"]
-- Order: any
-- Sample: [["Jon",250],["Max",300],["Uma",400]]
-- Extended: [["Ivy",400],["Jon",250],["Kai",200],["Max",300],["Rio",400],["Uma",400]]

SELECT customer, sum(price) AS paid
FROM seats
WHERE customer IS NOT NULL
GROUP BY customer;
