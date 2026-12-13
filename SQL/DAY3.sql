/*
MySQL
Database
is collection of organized data into related tables

super medical store
products
pid  pname   price purchase_qty  date          supplier
110  O2      12    100           11 July 2026   ABC Pharma 
..
....
.....

sales
sales_id  product  price qty  date          time    customer
1201      O2 	   25    10   25 july 2026  8:00    Noman


employees
eid ename salary  education experience
1   Sawez 15000   B Pharm   2
2   Saddan 12000  D Pharm   1
SQL   	      
CRUD
*/

-- CREATE DATABASE super_medicals;
-- SHOW DATABASES;
USE super_medicals;
-- CREATE TABLE products(
-- pid INT PRIMARY KEY,
-- pname VARCHAR(100),
-- price DECIMAL(10,2),
-- qty INT,
-- order_time TIME,
-- order_date DATE
-- );
SHOW TABLES;
-- INSERT INTO products(pid,pname,price,qty,order_time,order_date) VALUES(101,"O2",12,10,'6:30:00','2026-11-26');
SELECT * FROM products;








