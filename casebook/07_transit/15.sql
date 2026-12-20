-- Task: Compute the savings per card under a daily fare cap of 60
-- Columns: ["card","savings"]
-- Order: any
-- Sample: [["A",15],["B",15],["C",10]]
-- Extended: [["A",65],["B",15],["C",35]]

SELECT card, max(sum(fare)-60, 0) AS savings
FROM trips
GROUP BY card;
