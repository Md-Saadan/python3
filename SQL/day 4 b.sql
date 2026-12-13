-- INSERT INTO students (name, age, city) 
-- VALUES ('Rahul', 21, 'Mumbai'), ('Priya', 22, 'Pune');

-- SELECT * FROM students;
CREATE DATABASE IF NOT EXISTS mera_database;
USE mera_database;

CREATE TABLE IF NOT EXISTS students (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    age INT,
    city VARCHAR(50)
);

INSERT INTO students (name, age, city) 
VALUES ('Rahul', 21, 'Mumbai'), ('Priya', 22, 'Pune');
SELECT * FROM  Students;


