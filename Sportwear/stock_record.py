from tkinter import *
from tkinter import ttk

def open_Stock_Record():

    Stock_Record=Tk()
    #Title 
    Stock_Record.title("Information") 

    # Heading
    heading=Label(Stock_Record,text=" Tree View Of Stock Records ",font=("Arial",16,"bold"),padx=20,pady=20)
    heading.grid(row=0,column=0,columnspan=5)
    # Tree View Declration
    mycols=["Ord_id","qty","DOB_Stock"]
    tree1=ttk.Treeview(Stock_Record,columns=mycols,show="headings",height=5)

    # Create colums
    tree1.column("Ord_id",anchor=CENTER,width=70)
    tree1.column("qty",anchor=CENTER,width=150)
    tree1.column("DOB_Stock",anchor=CENTER,width=100)
    # tree1.column("City",anchor=CENTER,width=50)

    # Create colums Heading
    tree1.heading("Ord_id",text="Order_id")
    tree1.heading("qty",text="qty")
    tree1.heading("DOB_Stock",text="DOB of Stock")
    # tree1.heading("City",text="City")
    tree1.grid(row=1,column=0,padx=10,pady=10)

    Stock_Record.mainloop()