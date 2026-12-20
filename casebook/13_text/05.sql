-- Task: List unique lowercase cities alphabetically
-- Columns: ["place"]
-- Order: required
-- Sample: [["delhi"],["kolkata"],["pune"]]
-- Extended: [["delhi"],["kolkata"],["pune"]]

SELECT DISTINCT lower(city) AS place
FROM contacts
ORDER BY place;
