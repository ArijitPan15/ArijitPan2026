-- Task: Compute the share of all listening seconds for each played artist to one decimal
-- Columns: ["artist","share"]
-- Order: any
-- Sample: [["Ace",64.9],["Gia",35.1],["Jun",0.0]]
-- Extended: [["Ace",44.9],["Dev",18.5],["Gia",36.1],["Jun",0.5]]

SELECT artist, round(100.0 * sum(seconds) / sum(sum(seconds)) OVER (), 1) AS share
FROM plays
JOIN tracks ON track = tracks.id
GROUP BY artist;
