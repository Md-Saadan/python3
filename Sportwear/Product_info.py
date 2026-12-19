# Create  Window For Product Information 
from tkinter import *
from db_script import conn
from tkinter import messagebox

def open_Product_info():
    # 
    def Submit():
        pid=Product_id.get().strip()
        pname=Product_name.get().strip()
        pcat=Product_category.get().strip()
        pr=Product_Price.get().strip()

        if not pid or not pr or not pcat or not pname:
            messagebox.showwarring("Missing Info","Please Fill all fields")

        # products Insert
        else:
            cursor=conn.cursor()
            Pro_insert='''
            INSERT INTO products(pid,pname,pcategory,price)
            VALUES(%s,%s,%s,%s)
            '''
            P1=(pid,pname,pcat,pr)
            cursor.execute(Pro_insert,P1)
            conn.commit()

            cursor.execute("SELECT * FROM products ")
            for x in cursor.fetchall():
                print(x)

            Product_id.delete(0,END)
            Product_name.delete(0,END)
            Product_category.delete(0,END)
            Product_Price.delete(0,END)

    product_info=Tk()
    #Title 
    product_info.title("Information")

    # Heading
    heading=Label(product_info,text=" Order Information ",font=("Arial",16,"bold"),padx=20,pady=20)
    heading.grid(row=0,column=0,columnspan=5)

    # Product_id
    L1=Label(product_info,text="Product_id :",font=("Arial",16,"bold"))
    L1.grid(row=1,column=0)
    Product_id=Entry(product_info,font=("Arial",16,"bold"))
    Product_id.grid(row=1,column=1,padx=10,pady=10)

    # Product_name
    L2=Label(product_info,text="Product_name :",font=("Arial",16,"bold"))
    L2.grid(row=2,column=0)
    Product_name=Entry(product_info,font=("Arial",16,"bold"))
    Product_name.grid(row=2,column=1,padx=10,pady=10)

    # Product_category
    L3=Label(product_info,text="Product_category :",font=("Arial",16,"bold"))
    L3.grid(row=3,column=0)
    Product_category=Entry(product_info,font=("Arial",16,"bold"))
    Product_category.grid(row=3,column=1,padx=10,pady=10)

    # Price
    L4=Label(product_info,text="Product_Price :",font=("Arial",16,"bold"))
    L4.grid(row=4,column=0)
    Product_Price=Entry(product_info,font=("Arial",16,"bold"))
    Product_Price.grid(row=4,column=1,padx=10,pady=10)

    b1=Button(product_info,text="Sumbit",font=("Arial",16,"bold"),command=Submit)
    b1.grid(row=5,column=0,padx=25)
    
    b2=Button(product_info,text="Exit",font=("Arial",16,"bold"),command=product_info.destroy)
    b2.grid(row=5,column=1,padx=25)
    
    product_info.mainloop()
open_Product_info()
