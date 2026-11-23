from tkinter import *
from tkinter import messagebox
from tkinter import ttk

root=Tk()
root.title("Simple Application")

heading=Label(root,text="REGISTRATION FORM",font=("Arial",16,"bold"),bg="#DCFFFA")
heading.pack(fill="x",pady=10)
form=Frame(root,bg="#DCFFFA",padx=25,pady=15)
form.pack(padx=20,pady=10)
root.resizable(False,False)

# with open("Student_Data.txt","w") as f1:
#     f1.write()

def Display():

    # print("Ragestration IS Completed")
    if un.get()=="" or em.get()=="" or no.get()=="" or pass1.get()=="" or pass2.get()=="" :
        messagebox.showwarning("warning!","Please Fill All Fields")
    else:
        if pass1.get()!=pass2.get():
            messagebox.showerror("error!","Password Does Not Matched")
        else:
            messagebox.showinfo("Success!","Ragestration is Successful")
            print(f" username={un.get()} \n gmail={em.get()} \n Number={no.get()} \n Password={pass1.get()} \n Verify={pass2.get()} \n")

    if gender.get()=="Male":
        g="Male"
    elif gender.get()=="Female":
        g="Female"
    else:
        g="Blank"

    skills=[]
    if p.get()==1:
        skills.append("Python")
    if h.get()==1:
        skills.append("html")
    if s.get()==1:
        skills.append("sql")
    if j.get()==1:
        skills.append("Javascript")
    print(skills)
    print(edu.get())
    print(Student_age.get())

    Data=""
    Data+=un.get()+"\t"+em.get()+"\t"+str(no.get())+"\t"+g+"\t"+edu.get()+"\t"+str(Student_age.get())+"\t"+str(skills)+"\t"+pass1.get()+"\t"+pass2.get()+"\n"
    with open("Student_Data.txt","a") as f1:
            f1.write(Data)
            f1.close()

un=StringVar()
em=StringVar()
no=StringVar()
pass1=StringVar()
pass2=StringVar()
gender=StringVar(value="Male")
p=IntVar(value=0)
s=IntVar(value=0)
j=IntVar(value=0)
h=IntVar(value=0)
edu=StringVar(value="None")
Student_age=IntVar(value=20)

def Exit():
    root.destroy()
    print("Exit the Application! ")


L1=Label(form,text="Enter User Name: ",font=("Arial",16,"bold"),anchor="w",justify="left",width=15)
L1.grid(row=0,column=0,)
username=Entry(form,font=("Arial",16,"bold"),textvariable=un)
username.grid(row=0,column=1,padx=10,pady=10)

L2=Label(form,text="Enter Gmail: ",font=("Arial",16,"bold"),anchor="w",justify="left",width=15)
L2.grid(row=1,column=0,)
entergmail=Entry(form,font=("Arial",16,"bold"),textvariable=em)
entergmail.grid(row=1,column=1,padx=10,pady=10)

L3=Label(form,text="Enter Mobile Number : ",font=("Arial",16,"bold"),anchor="w",justify="left",width=20)
L3.grid(row=2,column=0)
mobile_number=Entry(form,font=("Arial",16,"bold"),textvariable=no)
mobile_number.grid(row=2,column=1,padx=10,pady=10)

L4=Label(form,text=" Enter Gender: ",font=("Arial",16,"bold"),padx=10,pady=10,anchor="w",justify="left",width=15)
L4.grid(row=3,column=0)

m=Radiobutton(form,text="Male",font=("Arial",16,"bold"),value="Male",variable=gender,anchor="w",justify="left",width=15)
m.grid(row=4,column=0,padx=10,pady=10)
f=Radiobutton(form,text="Female",font=("Arial",16,"bold"),value="Female",variable=gender,anchor="w",justify="left",width=15)
f.grid(row=4,column=1,padx=10,pady=10)

L5=Label(form,text=" Select Education: ",font=("Arial",16,"bold"),padx=10,pady=10,anchor="w",justify="left",width=15)
L5.grid(row=5,column=0)

education=ttk.Combobox(form,values=["None","SSC","HSC","Diploma","BE","BCA","BCS","BA"],font=("Arial",12,"bold"),textvariable=edu,)
education.grid(row=5,column=1)

L5=Label(form,text="Select Age: ",font=("Arial",16,"bold"),anchor="w",justify="left",width=15)
L5.grid(row=6,column=0)

age=ttk.Spinbox(form,from_=15,to=50,textvariable=Student_age,font=("Arial",12,"bold"))
age.grid(row=6,column=1)

L5=Label(form,text="Enter Skill: ",font=("Arial",16,"bold"),anchor="w",justify="left",width=15)
L5.grid(row=7,column=0,padx=10,pady=10)

python=Checkbutton(form,text="Python",font=("Arial",16,"bold"),variable=p,anchor="w",justify="left",width=15)
python.grid(row=8,column=0)
html=Checkbutton(form,text="html",font=("Arial",16,"bold"),variable=h,anchor="w",justify="left",width=15)
html.grid(row=9,column=0)
sql=Checkbutton(form,text="SQL",font=("Arial",16,"bold"),variable=s,anchor="w",justify="left",width=15)
sql.grid(row=10,column=0)
Javascript=Checkbutton(form,text="Javascript",font=("Arial",16,"bold"),variable=j,anchor="w",justify="left",width=15)
Javascript.grid(row=11,column=0)

L6=Label(form,text="Password : ",font=("Arial",16,"bold"),anchor="w",justify="left",width=15)
L6.grid(row=12,column=0)
Password=Entry(form,font=("Arial",16,"bold"),show="*",textvariable=pass1)
Password.grid(row=12,column=1,padx=10,pady=10)

L7=Label(form,text="Verify Password: ",font=("Arial",16,"bold"),anchor="w",justify="left",width=15)
L7.grid(row=13,column=0)
verify_password=Entry(form,font=("Arial",16,"bold"),show="*",textvariable=pass2)
verify_password.grid(row=13,column=1,padx=10,pady=10)

button1=Button(form,text="Submit",font=("Arial",16,"bold"),bg="green",fg="white",padx=20,command=Display,anchor="w",justify="left",width=15)
button1.grid(row=14,column=0)

button2=Button(form,text="Exit",font=("Arial",16,"bold"),bg="red",fg="white",padx=20,command=Exit,anchor="w",justify="left",width=15)
button2.grid(row=14,column=1)

root.mainloop()

