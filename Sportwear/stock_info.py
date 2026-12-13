from tkinter import *

def open_stock_info():

    stock_info=Tk()
    #Title 
    stock_info.title("Information") 

    # Heading
    heading=Label(stock_info,text=" Stock Information ",font=("Arial",16,"bold"),padx=20,pady=20)
    heading.grid(row=0,column=0,columnspan=5)

    # Order_id
    L1=Label(stock_info,text="Order_id :",font=("Arial",16,"bold"))
    L1.grid(row=1,column=0)
    Order_id=Entry(stock_info,font=("Arial",16,"bold"))
    Order_id.grid(row=1,column=1,padx=10,pady=10)

    # qty
    L2=Label(stock_info,text="qty :",font=("Arial",16,"bold"))
    L2.grid(row=2,column=0)
    qty=Entry(stock_info,font=("Arial",16,"bold"))
    qty.grid(row=2,column=1,padx=10,pady=10)

    # Date of Stock
    L3=Label(stock_info,text="Stocking Date :",font=("Arial",16,"bold"))
    L3.grid(row=3,column=0)
    Date=Entry(stock_info,font=("Arial",16,"bold"))
    Date.grid(row=3,column=1,padx=10,pady=10)

    # Sumbit Button
    b1=Button(stock_info,text="Sumbit",font=("Arial",16,"bold"))
    b1.grid(row=4,column=0,padx=25)

    # Exit Button 
    b2=Button(stock_info,text="Exit",font=("Arial",16,"bold"),command=stock_info.destroy)
    b2.grid(row=4,column=1,padx=25)
        
    stock_info.mainloop()
    