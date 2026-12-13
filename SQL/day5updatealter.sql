-- Day 6: Alter and Update
-- SHOW DATABASES;
USE school;
-- SHOW TABLES;
/*
CREATE TABLE students
(roll INT PRIMARY KEY auto_increment,
student_name VARCHAR(50),
gender VARCHAR(6),
marks INT
);
INSERT INTO students(student_name,gender,marks) VALUES
("Noman","Male",452),
("Faisal","Male",365),
("Sana","Female",145),
("Zaid","Male",285),
("Uzma","Female",325),
("Aabid","Male",420),
("Sawez","Male",521);
*/

SELECT * FROM students;
# UPDATE
/*
UPDATE students
SET student_name="Aadil", marks=455
WHERE roll=6;

UPDATE students
SET marks=marks+5
WHERE gender='Male';


ALTER TABLE students
ADD COLUMN city VARCHAR(20) DEFAULT 'Malegaon';

ALTER TABLE students
ADD COLUMN class VARCHAR(40) DEFAULT 'X' AFTER student_name;

ALTER TABLE students 
ADD COLUMN seat_no VARCHAR(7) FIRST;
*/

ALTER TABLE students
DROP COLUMN class,
DROP COLUMN city;

SELECT * FROM students;
