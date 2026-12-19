from tkinter import *
from tkinter import ttk

def open_Product_Record():

    Product_Record=Tk()
    #Title 
    Product_Record.title("Information") 

    # Heading
    heading=Label(Product_Record,text=" Tree View Of Product Records ",font=("Arial",16,"bold"),padx=20,pady=20)
    heading.grid(row=0,column=0,columnspan=5)

    # Tree View Declration
    mycols=["Product_id","Product_Name","pcategory","Price"]
    tree1=ttk.Treeview(Product_Record,columns=mycols,show="headings",height=5)
    
    # Create colums
    tree1.column("Product_id",anchor=CENTER,width=70)
    tree1.column("Product_Name",anchor=CENTER,width=150)
    tree1.column("pcategory",anchor=CENTER,width=100)
    tree1.column("Price",anchor=CENTER,width=50)
    
    # Create colums Heading
    tree1.heading("Product_id",text="Product_id")
    tree1.heading("Product_Name",text="Product_Names")
    tree1.heading("pcategory",text="pcategory")
    tree1.heading("Price",text="Price")
    tree1.grid(row=1,column=0,padx=10,pady=10)
    
    Product_Record.mainloop()