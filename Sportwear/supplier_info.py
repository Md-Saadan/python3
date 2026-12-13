# Create  Window For Supplier Information 
from tkinter import *

def open_Supplier_info():

    Supplier_info=Tk()
    #Title 
    Supplier_info.title("Information") 

    # Heading
    heading=Label(Supplier_info,text=" Supplier Information ",font=("Arial",16,"bold"),padx=20,pady=20)
    heading.grid(row=0,column=0,columnspan=5)

    # Supplier_id
    L1=Label(Supplier_info,text="Supplier_id :",font=("Arial",16,"bold"))
    L1.grid(row=1,column=0)
    Supplier_id=Entry(Supplier_info,font=("Arial",16,"bold"))
    Supplier_id.grid(row=1,column=1,padx=10,pady=10)

    # Supplier_name
    L2=Label(Supplier_info,text="Supplier_name :",font=("Arial",16,"bold"))
    L2.grid(row=2,column=0)
    Supplier_name=Entry(Supplier_info,font=("Arial",16,"bold"))
    Supplier_name.grid(row=2,column=1,padx=10,pady=10)

    # Phone_no
    L3=Label(Supplier_info,text="Phone_no :",font=("Arial",16,"bold"))
    L3.grid(row=3,column=0)
    Phone_no=Entry(Supplier_info,font=("Arial",16,"bold"))
    Phone_no.grid(row=3,column=1,padx=10,pady=10)

    # Product_name
    L4=Label(Supplier_info,text="Product_name :",font=("Arial",16,"bold"))
    L4.grid(row=4,column=0)
    Product_name=Entry(Supplier_info,font=("Arial",16,"bold"))
    Product_name.grid(row=4,column=1,padx=10,pady=10)

    button1=Button(Supplier_info,text="Sumbit",font=("Arial",16,"bold"))
    button1.grid(row=5,column=0,padx=25)

    button2=Button(Supplier_info,text="Exit",font=("Arial",16,"bold"),command=Supplier_info.destroy)
    button2.grid(row=5,column=1,padx=25)
        
    Supplier_info.mainloop()




# open_Supplier_info()