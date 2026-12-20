-- Task: Show total onboard minutes per card
-- Columns: ["card","minutes"]
-- Order: any
-- Sample: [["A",70],["B",70],["C",80]]
-- Extended: [["A",124],["B",70],["C",110]]

SELECT card, sum(stop - start) AS minutes
FROM trips
GROUP BY card;
