# Create Simple Application For Online Shopping

from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from supplier_info import *
from customer_info import *
from Product_info import *
from stock_info import *
from supplier_record import *
from customer_records import *
from stock_record import *
from Product_record import *

# Supplier Function
def Display_Supplier_info():
    open_Supplier_info()

def Display_Supplier_Record():
    open_Supplier_Record()


# Product Funtion
def Display_Product_info():
    open_Product_info()

def Display_Product_Record():
    open_Product_Record()


# Customer Function
def Display_cus_info():
    open_cust_info()

def Display_cus_record():
    open_cus_Record()

# Stock Funtion
def Display_stock_info():
    open_stock_info()
def Display_stock_Record():
    open_Stock_Record()

root=Tk()
root.title("Sportwear")

# Heading
heading=Label(root,text="Sport Wear",font=("Cambria",16,"bold"),padx=20,pady=20)
heading.grid(row=0,column=0,columnspan=5)

# Supplier
S1=Label(root,text="Suppliers",font=("Cambria",16,"bold"),pady=8)
S1.grid(row=1,column=0,columnspan=2)
button1=Button(root,text="Entry",font=("Arial",16,"bold"),padx=25,pady=2,command=Display_Supplier_info)
button1.grid(row=2,column=0,padx=15)
button2=Button(root,text="Record",font=("Arial",16,"bold"),padx=25,pady=2,command=Display_Supplier_Record)
button2.grid(row=2,column=1,padx=(0,30),pady=2)

# Products
S2=Label(root,text="Products",font=("Cambria",16,"bold"),pady=8)
S2.grid(row=1,column=2,columnspan=3)
button3=Button(root,text="Entry",font=("Arial",16,"bold"),padx=25,pady=2,command=Display_Product_info)
button3.grid(row=2,column=3,padx=15)
button4=Button(root,text="Record",font=("Arial",16,"bold"),padx=25,pady=2,command=Display_Product_Record)
button4.grid(row=2,column=4,padx=(0,30),pady=2)

# Customer
S3=Label(root,text="Customer",font=("Cambria",16,"bold"),pady=8)
S3.grid(row=3,column=0,columnspan=2)
button5=Button(root,text="Entry",font=("Arial",16,"bold"),padx=25,pady=2,command=Display_cus_info)
button5.grid(row=4,column=0,padx=15)
button6=Button(root,text="Record",font=("Arial",16,"bold"),padx=25,pady=2,command=Display_cus_record)
button6.grid(row=4,column=1,padx=(0,30),pady=2)

# Stock
S4=Label(root,text="Stock",font=("Cambria",16,"bold"),pady=8)
S4.grid(row=3,column=2,columnspan=3)
button7=Button(root,text="Entry",font=("Arial",16,"bold"),padx=25,pady=2,command=Display_stock_info)
button7.grid(row=4,column=3,padx=15)
button8=Button(root,text="Record",font=("Arial",16,"bold"),padx=25,pady=2,command=Display_stock_Record)
button8.grid(row=4,column=4,padx=(0,30),pady=2)

button9=Button(root,text="Exit",font=("Arial",16,"bold"),padx=25,pady=2)
button9.grid(row=5,column=0,columnspan=5)

root.mainloop()



