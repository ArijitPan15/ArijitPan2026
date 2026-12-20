-- Task: List each card's first and last boarding time
-- Columns: ["card","first_start","last_start"]
-- Order: any
-- Sample: [["A",420,650],["B",425,710],["C",470,540]]
-- Extended: [["A",420,750],["B",425,710],["C",470,720]]

SELECT card, min(start) AS first_start, max(start) AS last_start
FROM trips
GROUP BY card;
