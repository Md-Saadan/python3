from tkinter import *
from tkinter import ttk


def open_Supplier_Record():

    Customer_Record=Tk()
    #Title 
    Customer_Record.title("Information") 

    # Heading
    heading=Label(Customer_Record,text=" Tree View Of Supplier Records ",font=("Arial",16,"bold"),padx=20,pady=20)
    heading.grid(row=0,column=0,columnspan=5)

    # Tree View Declration
    mycols=["Sup_id","Name","ph.no","City"]
    tree1=ttk.Treeview(Customer_Record,columns=mycols,show="headings",height=5)

    # Create colums
    tree1.column("Sup_id",anchor=CENTER,width=70)
    tree1.column("Name",anchor=CENTER,width=150)
    tree1.column("ph.no",anchor=CENTER,width=100)
    tree1.column("City",anchor=CENTER,width=50)

    # Create colums Heading
    tree1.heading("Sup_id",text="Supplier_id")
    tree1.heading("Name",text="Supplier_Names")
    tree1.heading("ph.no",text="ph.no")
    tree1.heading("City",text="City")
    tree1.grid(row=1,column=0,padx=10,pady=10)

    Customer_Record.mainloop()