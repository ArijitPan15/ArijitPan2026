-- Task: Show the join month and count of contacts by month in chronological order
-- Columns: ["month","signups"]
-- Order: required
-- Sample: [["2024-02",1],["2024-12",1],["2025-01",1],["2025-02",2],["2025-03",1]]
-- Extended: [["2024-02",1],["2024-12",1],["2025-01",1],["2025-02",2],["2025-03",1],["2025-04",2],["2025-05",1]]

SELECT strftime('%Y-%m', joined) AS month, count(*) AS signups
FROM contacts
GROUP BY month
ORDER BY month;
