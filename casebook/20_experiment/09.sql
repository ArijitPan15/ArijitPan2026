-- Task: Compute total order value per device
-- Columns: ["device","revenue"]
-- Order: any
-- Sample: [["desktop",70],["phone",160]]
-- Extended: [["desktop",160],["phone",290]]

SELECT device, sum(amount) AS revenue
FROM members m
JOIN actions ON member = m.id
GROUP BY device;
