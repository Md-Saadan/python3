# Create  Window For Customer Information 
from tkinter import *
from db_script import conn
from tkinter import messagebox

def open_cust_info():

    def Submit():
        cid=Cust_id.get().strip()
        cname=Cust_name.get().strip()
        ph=Phone_no.get().strip()
        city=Enter_City.get().strip()
        # ad=Enter_Adress.get().strip()

        if not cid or not cname or not ph or not city:
            messagebox.showwarring("Missing Info","Please Fill all fields")

        else:
            cursor=conn.cursor()
            Cust_insert='''
            INSERT INTO Customer(cust_id,cust_name,ph_no,city)
            VALUES(%s,%s,%s,%s)
            '''

            C1=(cid,cname,ph,city)
            cursor.execute(Cust_insert,C1)
            conn.commit()

            cursor.execute("SELECT * FROM Customer ")
            for x in cursor.fetchall():
                print(x)

            Cust_id.delete(0,END)
            Cust_name.delete(0,END)
            Phone_no.delete(0,END)
            Enter_City.delete(0,END)
            # Enter_Adress.delete(0,END)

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

