-- Task: List distinct method and path combinations in lexical order
-- Columns: ["verb","path"]
-- Order: required
-- Sample: [["GET","/books"],["GET","/books/4"],["GET","/users"],["POST","/books"]]
-- Extended: [["GET","/books"],["GET","/books/4"],["GET","/users"],["POST","/books"],["POST","/users"]]

SELECT DISTINCT verb, path
FROM requests
ORDER BY verb, path;
