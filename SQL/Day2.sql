-- SHOW DATABASES;
CREATE DATABASE IF NOT EXISTS company;
-- SHOW DATABASES;
USE company;
/*CREATE TABLE orders(
order_id INT AUTO_INCREMENT PRIMARY KEY,
product_name VARCHAR(50) NOT NULL,
price DECIMAL(10,2) NOT NULL,
city  VARCHAR (20) DEFAULT("Mumbai"),
qty INT ,
order_year YEAR,
order_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)*/
SHOW TABLES;
DESCRIBE orders;
INSERT INTO orders(product_name,price,city,qty,order_year) VALUES("Mouse",450,"Malegaon",10,2025)

