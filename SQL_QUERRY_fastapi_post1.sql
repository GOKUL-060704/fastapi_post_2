SELECT id,name,price FROM "Productss";


SELECT * FROM "Productss";


SELECT id AS IDNUM FROM "Productss";


SELECT * FROM "Productss"
WHERE id = 6;

SELECT * FROM "Productss";

SELECT * FROM "Productss" WHERE price = 80;

SELECT * FROM "Productss" WHERE price > 50;

SELECT * FROM "Productss" WHERE price >= 50;


SELECT * FROM "Productss" WHERE inventory not in (0);

SELECT * FROM "Productss" WHERE inventory in (13,0);


SELECT * FROM "Productss" WHERE price > 50 and inventory = 0;

SELECT * FROM "Productss" WHERE id in(1,2,3,4);

SELECT * FROM "Productss" WHERE name LIKE 'T%';

SELECT * FROM "Productss" WHERE name NOT LIKE 'T%';

SELECT * FROM "Productss"
ORDER BY name ASC;

SELECT * FROM "Productss"
ORDER BY name DESC;


SELECT * FROM "Productss"
LIMIT 2;

-- it will remove first 2 rest it will come
SELECT * FROM "Productss"
OFFSET 2;

-- inset the value into the table
INSERT INTO "Productss" (name,price,inventory) VALUES ('GOKUL',340,6);

-- insert the vlaues in the table and return the inseted value from the data base
INSERT INTO "Productss" (name,price,inventory) VALUES ('Bottle',340,6) returning *;;


-- inserting multiple values in the table 
INSERT INTO "Productss" (name,price,inventory) VALUES ('Spoon',30,3),('Cup',300,2) returning *;


-- DELETE the values isn the tabble 

DELETE FROM "Productss" WHERE id = 15;

UPDATE "Productss" SET name = 'oooooooo' , price = 44444 WHERE id = 14 returning *;  

-- LEFT  JOIN 
--  it will give full table of left table and matching value of right table if there is no matching value in the right table it will give null value

Select * From posts_1 LEFT JOIN users on posts_1.owner_id = users.id; 

Select posts_1.* From posts_1 LEFT JOIN users on posts_1.owner_id = users.id;

Select users.* From posts_1 LEFT JOIN users on posts_1.owner_id = users.id;


-- Right Join 

-- it will give full table of right table and matching value of left table if there is no matching value in the left table it will give null value

Select * From posts_1 RIGHT JOIN users on posts_1.owner_id = users.id; 



Select users.id,count(*) From posts_1 RIght JOIN users on posts_1.owner_id = users.id GROUP BY users.id;



Select users.id,count(posts_1.id) From posts_1 RIght JOIN users on posts_1.owner_id = users.id GROUP BY users.id; 

Select users.id,users.email,count(posts_1.id) as user_post_count From posts_1 RIght JOIN users on posts_1.owner_id = users.id GROUP BY users.id;

select * FROM posts_1 LEFT JOIN votes on posts_1.id = votes.post_id ; 

select posts_1.id,count(votes.post_id) as votes FROM posts_1 LEFT JOIN votes on posts_1.id = votes.post_id GROUP BY posts_1.id;