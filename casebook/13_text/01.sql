-- Task: Remove surrounding spaces from each display name
-- Columns: ["id","display_name"]
-- Order: any
-- Sample: [[1,"Ria Das"],[2,"RIA das"],[3,"Jay Li"],[4,"Max"],[5,"Dee Roy"],[6,"Ajay Mal"]]
-- Extended: [[1,"Ria Das"],[2,"RIA das"],[3,"Jay Li"],[4,"Max"],[5,"Dee Roy"],[6,"Ajay Mal"],[7,"Kim Lee"],[8,"Jin"],[9,"Jay Li"]]

SELECT id, trim(name) AS display_name
FROM contacts;
