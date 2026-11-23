from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import csv

def Exit():
    root.destroy()

def Reset():
    st.set("")
    gender.set("Male")
    Roll_Number.set(1)
    c.set("None")
    mat.set(0)
    sci.set(0)
    eng.set(0)

def Display():
    print("Your Form IS Submiteted")
    # with open("Student_Details.CSV","w") as f1:
    #     pass

    total= mat.get()+sci.get()+eng.get()
    percentage=total/3

    if percentage >= 90:
        grade="A+"
    elif percentage >=80:
        grade="A"
    elif percentage >=70:
        grade="B"
    elif percentage >=60:
        grade="c"
    else :
        grade="Fail"
    with open("Student_Details.CSV","a") as f1:
        w=csv.writer(f1)
        w.writerow([st.get(),Roll_Number.get(),gender.get(),mat.get(),sci.get(),eng.get(),total,percentage,grade])
        messagebox.showinfo("Susscces","Student Details Filled Sussccesfully")

root=Tk()
root.title("Student Application Form")
st=StringVar()
gender=StringVar(value="Male")
Roll_Number=IntVar(value=2)
c=IntVar(value="None")
mat=IntVar()
sci=IntVar()
eng=IntVar()

H1=Label(root,text="Student Registration Form",font=("Arial",16,"bold"))
H1.grid(row=0,column=0,columnspan=3)

L1=Label(root,text="Student Name: ",font=("Arial",16,"bold"),anchor="w",justify="left",width=15)
L1.grid(row=1,column=0,)
username=Entry(root,font=("Arial",16,"bold"),textvariable=st)
username.grid(row=1,column=1,padx=10,pady=10)

L2=Label(root,text=" Enter Gender: ",font=("Arial",16,"bold"),padx=10,pady=10,anchor="w",justify="left",width=15)
L2.grid(row=2,column=0)

m=Radiobutton(root,text="Male",font=("Arial",16,"bold"),value="Male",variable=gender,anchor="w",justify="left",width=15)
m.grid(row=2,column=1,padx=10,pady=10)
f=Radiobutton(root,text="Female",font=("Arial",16,"bold"),value="Female",variable=gender,anchor="w",justify="left",width=15)
f.grid(row=2,column=2,padx=10,pady=10)

L3=Label(root,text="Roll Number: ",font=("Arial",16,"bold"),anchor="w",justify="left",width=15)
L3.grid(row=3,column=0)
age=ttk.Spinbox(root,from_=1,to=100,textvariable=Roll_Number,font=("Arial",12,"bold"))
age.grid(row=3,column=1)

L4=Label(root,text=" Class : ",font=("Arial",16,"bold"),padx=10,pady=10,anchor="w",justify="left",width=15)
L4.grid(row=4,column=0)
Class=ttk.Combobox(root,values=["None","First","Second","Third","Forth","Fifth","Seventh","Eighth","Ninth","Tenth"],font=("Arial",12,"bold"),textvariable=c,)
Class.grid(row=4,column=1)

L5=Label(root,text="Enter Marks:  ",font=("Arial",16,"bold"),anchor="w",justify="left",width=15)
L5.grid(row=5,column=0,)

L6=Label(root,text="Maths:  ",font=("Arial",16,"bold"),anchor="w",justify="left",width=15)
L6.grid(row=6,column=0,)
Maths=Entry(root,font=("Arial",16,"bold"),textvariable=mat)
Maths.grid(row=6,column=1,padx=10,pady=10)

L7=Label(root,text="Science: ",font=("Arial",16,"bold"),anchor="w",justify="left",width=15)
L7.grid(row=7,column=0,)
Science=Entry(root,font=("Arial",16,"bold"),textvariable=sci)
Science.grid(row=7,column=1,padx=10,pady=10)

L8=Label(root,text="English: ",font=("Arial",16,"bold"),anchor="w",justify="left",width=15)
L8.grid(row=8,column=0,)
English=Entry(root,font=("Arial",16,"bold"),textvariable=eng)
English.grid(row=8,column=1,padx=10,pady=10)

button1=Button(root,text="Submit",font=("Arial",16,"bold"),bg="green",fg="white",padx=15,command=Display,anchor="w",justify="left",width=10)
button1.grid(row=9,column=0,padx=10,pady=10)

button2 = Button(root, text="Reset",font=("Arial",16,"bold"),bg="red", fg="white",padx=15, command=Reset,width=10)
button2.grid(row=9, column=1, padx=10, pady=10)

button3 = Button(root, text="Exit",font=("Arial",16,"bold"),bg="blue", fg="white",padx=15, command=Exit,width=10)
button3.grid(row=9, column=2, padx=10, pady=10)

root.mainloop()