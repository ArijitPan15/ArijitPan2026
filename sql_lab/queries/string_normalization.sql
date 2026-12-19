-- Build normalized lower-case names for lookup examples.
-- Expected: [[1,"ada"],[2,"ben"],[3,"chitra"],[4,"dev"],[5,"esha"]]

SELECT id,lower(trim(name)) FROM customers ORDER BY id;
