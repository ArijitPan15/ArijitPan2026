-- Task: Compute total listening minutes per listener to two decimals
-- Columns: ["listener","minutes"]
-- Order: any
-- Sample: [["A",4.58],["B",5.17],["D",11.83]]
-- Extended: [["A",8.4],["B",8.5],["D",14.25]]

SELECT listener, round(sum(seconds) / 60.0, 2) AS minutes
FROM plays
GROUP BY listener;
