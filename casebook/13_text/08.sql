-- Task: Extract the local part of every present handle
-- Columns: ["id","local_name"]
-- Order: any
-- Sample: [[1,"rdas"],[2,"RDAS"],[3,"jay"],[5,"dee+lab"],[6,"ajay"]]
-- Extended: [[1,"rdas"],[2,"RDAS"],[3,"jay"],[5,"dee+lab"],[6,"ajay"],[7,"kim"],[8,"jin"]]

SELECT id, substr(handle, 1, instr(handle, '@')-1) AS local_name
FROM contacts
WHERE handle IS NOT NULL;
