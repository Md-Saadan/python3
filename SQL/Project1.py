import mysql.connector
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="bismillah",
    database="Sportwears"
)
mycursor=conn.cursor()
'''
mycursor.execute("CREATE DATABASE IF NOT EXISTS Sportwears")
mycursor.execute("SHOW DATABASES")
for x in mycursor:
    print(x)
'''
# CREATE SUPPLIER TABLE
sup='''
    CREATE TABLE IF NOT EXISTS Supplier(
    supplier_id INT PRIMARY KEY AUTO_INCREMENT,
    supplier_name VARCHAR(50) NOT NULL,
    products VARCHAR(60) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    Phone_no VARCHAR(15) NOT NULL
)
'''
mycursor.execute(sup)
mycursor.execute("SHOW TABLE")
for x in mycursor:
    print(x)

# CREATE PURCHASE TABLE
pur='''
    CREATE TABLE IF NOT EXISTS Purchase(
    p_id INT PRIMARY KEY AUTO_INCREMENT,
    supplier_id INT NOT NULL,
    p_id INT NOT NULL ,
    qty SMALLINT NOT NULL,
    purchase_date TIME_STAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(Supplier_id)REFRANCE Supplier(Supplier_id),
    FOREIGN KEY(p_id)REFRANCE Order(p_id)
    )
'''

mycursor.execute(pur)
mycursor.execute("SHOW TABLE")
for x in mycursor:
    print(x)

# CREATE ORDER TABLE
ord='''
    CREATE TABLE IF NOT EXISTS Order(
    p_id INT PRIMARY KEY AUTO_INCREMENT,
    suppliINT NOT NULL,
    p_id INT NOT NULL ,
    qty SMALLINT NOT NULL,
)
'''



conn.close()

