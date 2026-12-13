from tkinter import *
from tkinter import ttk
import csv

def Show_Data():
    with open("Student_Data.CSV","r") as f1:
        csvReader=csv.reader(f1)
        next(csvReader)
        for lines in csvReader:
            # print(lines)
            tree1.insert("",END,values=(lines[0],lines[1],lines[2],lines[3])) 

root=Tk()
root.title("Student Data")
H1=Label(root,text="Student Info",font=("Arial",16,"bold"))
H1.grid(row=0,column=0,columnspan=2)

# Tree View Declration
mycols=["Sr.no","Name","Gender","Age"]
tree1=ttk.Treeview(root,columns=mycols,show="headings",height=5)

# Create colums
tree1.column("Sr.no",anchor=CENTER,width=60)
tree1.column("Name",anchor=CENTER,width=150)
tree1.column("Gender",anchor=CENTER,width=100)
tree1.column("Age",anchor=CENTER,width=50)

# Create colums Heading
tree1.heading("Sr.no",text="Serial no")
tree1.heading("Name",text="Student Names")
tree1.heading("Gender",text="Gender")
tree1.heading("Age",text="Age")

# Add Data into Tree
Sr=[1,2,3,4,5]
Name=["Ali","Sara","Zubiya","Zeba","Armash"]
Gender=["Male","Female","Female","Female","Male"]
Age=[18,19,20,21,22]

# for i in range (len(Sr)):
#     tree1.insert("",END,values=(Sr[i],Name[i],Gender[i],Age[i]))
tree1.grid(row=1,column=0,padx=10,pady=10)

b1=Button(root,text="Populate Data",font=("Arial",16,"bold"),command=Show_Data)
b1.grid(row=2,column=0)
root.mainloop()
