# Create  Window For Customer Information 
from tkinter import *

def open_cust_info():

    Cust_info=Tk()
    #Title 
    Cust_info.title("Information") 

    # Heading
    heading=Label(Cust_info,text=" Customer Information ",font=("Arial",16,"bold"),padx=20,pady=20)
    heading.grid(row=0,column=0,columnspan=5)

    # Supplier_id
    L1=Label(Cust_info,text="Cust_id :",font=("Arial",16,"bold"))
    L1.grid(row=1,column=0)
    Cust_id=Entry(Cust_info,font=("Arial",16,"bold"))
    Cust_id.grid(row=1,column=1,padx=10,pady=10)

    # Cust_name
    L2=Label(Cust_info,text="Cust_name :",font=("Arial",16,"bold"))
    L2.grid(row=2,column=0)
    Cust_name=Entry(Cust_info,font=("Arial",16,"bold"))
    Cust_name.grid(row=2,column=1,padx=10,pady=10)

    # Phone_no
    L3=Label(Cust_info,text="Phone_no :",font=("Arial",16,"bold"))
    L3.grid(row=3,column=0)
    Phone_no=Entry(Cust_info,font=("Arial",16,"bold"))
    Phone_no.grid(row=3,column=1,padx=10,pady=10)

    # City
    L4=Label(Cust_info,text="Enter_City :",font=("Arial",16,"bold"))
    L4.grid(row=4,column=0)
    Enter_City=Entry(Cust_info,font=("Arial",16,"bold"))
    Enter_City.grid(row=4,column=1,padx=10,pady=10)

    # Address
    L5=Label(Cust_info,text="Enter_Adress:",font=("Arial",16,"bold"))
    L5.grid(row=4,column=0)
    Enter_Adress=Entry(Cust_info,font=("Arial",16,"bold"))
    Enter_Adress.grid(row=4,column=1,padx=10)

    b1=Button(Cust_info,text="Sumbit",font=("Arial",16,"bold"))
    b1.grid(row=5,column=0,padx=25)
    
    b2=Button(Cust_info,text="Exit",font=("Arial",16,"bold"),command=Cust_info.destroy)
    b2.grid(row=5,column=1,padx=25)

    Cust_info.mainloop()

