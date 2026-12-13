-- SHOW DATABASES;
CREATE DATABASE IF NOT EXISTS Ecommerce;
USe Ecommerce;
/*
-- create customer table 
CREATE TABLE IF NOT EXISTS Customer(
cus_id INT AUTO_INCREMENT PRIMARY KEY,
cust_name VARCHAR(50) NOT NULL,
gender VARCHAR(30) CHECK (gender IN ("Male","Female")),
email VARCHAR(50) NOT NULL,
historys VARCHAR(40)
);

-- create order table;
CREATE TABLE IF NOT EXISTS orders(
order_id INT AUTO_INCREMENT PRIMARY KEY,
product_id INT NOT NULL,
qty SMALLINT NOT NULL,
order_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- create products table
CREATE TABLE IF NOT EXISTS products(
product_id INT AUTO_INCREMENT PRIMARY KEY,
product_name VARCHAR(50) NOT NULL,
category VARCHAR(50) NOT NULL,
price DECIMAL(8,2) NOT NULL,
stock_qty SMALLINT
);


DESCRIBE Customer;
INSERT INTO Customer(cust_name,gender,email)VALUES('Adil','Male','adil123@gmail.com'),('Sara','Female','sara864@gmail.com'),
('Zeba','Female','zeba321@gmail.com');

DESCRIBE TABLE orders;
INSERT INTO orders(product_id,qty)VALUES(101,10),(102,20);
*/

DESCRIBE TABLE products;
INSERT INTO products(product_name,category,price,stock_qty)VALUES("Mouse","Electonic",300,50),("Keyboard","Electonic",300,50),
("Monitor","Electonic",300,50);