import mysql.connector
conn=mysql.connector.connect(
        host="localhost",
        user="root",
        password="bismillah",
        database="comms"
    )
mycursor=conn.cursor()
'''
mycursor.execute("CREATE DATABASE IF NOT EXISTS comms")
mycursor.execute("SHOW DATABASES")
for x in mycursor:
    print(x)
'''
q='''
CREATE TABLE products(
pid INT PRIMARY KEY AUTO_INCREMENT ,
pname VARCHAR(50) NOT NULL,
price DECIMAL(10,2) NOT NULL,
stock_qty INT NOT NULL,
supplier_name VARCHAR(50) NOT NULL
)
'''
# mycursor.execute(q)
'''
mycursor.execute("SHOW TABLES")
for x in mycursor:
    print(x)

'''
iq='''
INSERT INTO products(pname,price,stock_qty,supplier_name)
VALUES("N",22000,5,"Vivo")

'''
# mycursor.execute(iq)
# conn.commit()

sq='''
SELECT * FROM products
'''
'''
c=float(input("Enter the higest price : "))
sn=input("Enter supplier name: ")
'''
# q1='''SELECT * FROM products WHERE supplier_name= %s AND price<=%s'''
'''
mycursor.execute(q1,(sn,c,))
for x in mycursor.fetchall():
    print(x)
'''
"""
# insert more than one records
records=[("Web Camera",2500,10,"Intex"),
         ("Keyboard",500,20,"Logitech"),
         ("Power Cable",120,10,"Frontech"),
         ("Mouse",300,10,"Logitech"),
         ("SSD 256",4500,4,"Samsung"),
         ("SSD NVME 256",5500,4,"Sandisk"),
         ("HDD 1TB",7500,2,"WD")]
q2='''
    INSERT INTO products(pname,price,stock_qty,supplier_name)
    VALUES(%s,%s,%s,%s)
'''

# mycursor.executemany(q2,records)
# conn.commit()

sup=input("Enter Supplier name to update: ")
# mycursor.execute("UPDATE products SET price=price+0.1*price WHERE supplier_name=%s",(sup,))

mycursor.execute("DELETE FROM products WHERE supplier_name=%s",('Moto',))
conn.commit()
mycursor.execute("SELECT * FROM products")
for x in mycursor.fetchall():
    print(x)

"""
"""
records=[("Nothing 2A",42000,5,"Nothing"),
         ("Pixel 11",90000,4,"Pixel"),
         ("Moto g96",18000,2,"Motorola")]

q3='''
INSERT INTO products(pname,price,stock_qty,supplier_name)
VALUES(%s,%s,%s,%s)
'''
mycursor.executemany(q3,records)
conn.commit()"""

# mycursor.execute("DELETE FROM products WHERE supplier_name=%s",('mcare',))
# conn.commit()
# mycursor.execute("SELECT * FROM products")

records=[("Shoes",3500,5,"Puma"),
         ("Shoes",2000,4,"Addidas"),
         ("Shoes",6000,2,"Woodland")]

q4='''

INSERT INTO products(pname,price,stock_qty,supplier_name)
VALUES(%s,%s,%s,%s)
'''
mycursor.executemany(q4,records)
conn.commit()
for x in mycursor.fetchall():
    print(x)

conn.close()


