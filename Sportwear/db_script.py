import mysql.connector

conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="bismillah",
    database="LS_SPORT"
)
cursor=conn.cursor()
# cursor.execute("CREATE DATABASE LS_SPORT")

# Product Table
q1='''
CREATE TABLE products
(
pid INT PRIMARY KEY,
pname VARCHAR (50) NOT NULL,
pcategory VARCHAR (50) NOT NULL,
price DECIMAL (10,2)
)
'''

# cursor.execute(q1)
# cursor.execute("SHOW TABLES")
# for x in cursor:
#     print(x)


# Customer Table
cust='''
CREATE TABLE customer
(
cust_id VARCHAR(50) NOT NULL,
cust_name VARCHAR(50) NOT NULL,
ph_no INT,
city VARCHAR(30)
)
'''

# cursor.execute(cust)
# cursor.execute("SHOW TABLES")
# for x in cursor:
#     print(x)


# Supplier Table
supplier='''
CREATE TABLE Supplier
(
Supp_id VARCHAR(50) NOT NULL,
Supp_name VARCHAR(50) NOT NULL,
ph_no INT,
Product VARCHAR(30) NOT NULL
)
'''

# cursor.execute(supplier)
# cursor.execute("SHOW TABLES")
# for x in cursor:
#     print(x)

# Supplier Insert 
Supp_insert='''
INSERT INTO Supplier(Supp_id,Supp_name,ph_no,Product)
VALUES(%s,%s,%s,%s)
'''
S1=(100,"Raju",12252451,"Bat")
S2=(101,"Ali",36254654,"Cricket Kit")
S3=(102,"Ahmed",95849654,"Foot Ball Shoes")
S4=(103,"Rahul",25465795,"Tennies")

# cursor.execute(Supp_insert,S4)
# conn.commit()

# cursor.execute("SELECT * FROM Supplier ")
# for x in cursor:
#     print(x)

# products Insert
Pro_insert='''
INSERT INTO products(pid,pname,pcategory,price)
VALUES(%s,%s,%s,%s)
'''
P1=(1000,"T_Shirt","Simple",300)
P2=(1001,"T_Shirt","Priented",550)
P3=(1002,"Bat","Sports",2500)
P4=(1003,"Foot Ball","Sports",1200)
# cursor.execute(Pro_insert,P1)
# cursor.execute(Pro_insert,P2)
# cursor.execute(Pro_insert,P3)
# cursor.execute(Pro_insert,P4)
# conn.commit()

# cursor.execute("SELECT * FROM products ")
# for x in cursor:
#     print(x)


# Customer Insert
Cust_insert='''
INSERT INTO Customer(cust_id,cust_name,ph_no,city)
VALUES(%s,%s,%s,%s)
'''
C1=(100001,"Rahul",15246352,"Malegaon")
C2=(10002,"Priya",45285126,"Mumbai")
C3=(10003,"Ali",25365421,"Nashik")
C4=(10004,"Ahmed",15423654,"Puna")
# cursor.execute(Cust_insert,C1)
# cursor.execute(Cust_insert,C2)
# cursor.execute(Cust_insert,C3)
# cursor.execute(Cust_insert,C4)
# conn.commit()

# cursor.execute("SELECT * FROM customer")
# for x in cursor:
#     print(x)
    