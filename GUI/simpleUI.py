from tkinter import *
root=Tk()
# root.geometry("400x500")#
root.resizable(False,False)
root.title("Frist GUI Application")

title1=Label(root,text="This is a Simple Lable",font=("Arial",22,"bold"),padx=50)
title1.grid(row=0,column=0)

title2=Label(root,text="Second lable",font=("Candara",24,"bold"),pady=50)
title2.grid(row=0,column=1)

button1=Button(root,text="New Button",font=("Arial",18,"bold"),padx=20)
button1.grid(row=1,column=1)

button2=Button(root,text="Another button",font=("Arial",20,"bold"),padx=20)
button2.grid(row=1,column=2)      
root.mainloop()


# import tkinter as tk
# from tkinter import ttk, messagebox
# import re

# root = tk.Tk()
# root.title("Student Registration Form")
# root.geometry("750x850")
# root.resizable(False, False)
# root.configure(bg="#F8EAF1")

# # ---------------- Variables ----------------

# un = tk.StringVar()
# em = tk.StringVar()
# no = tk.StringVar()
# pass1 = tk.StringVar()
# pass2 = tk.StringVar()

# gender = tk.StringVar(value="Male")
# edu = tk.StringVar(value="None")
# Student_age = tk.IntVar(value=20)

# p = tk.IntVar()
# h = tk.IntVar()
# s = tk.IntVar()
# j = tk.IntVar()

# # ---------------- Styling ----------------

# style = ttk.Style()
# style.theme_use("clam")

# style.configure(
#     "TCombobox",
#     padding=5,
#     font=("Arial", 12)
# )

# style.configure(
#     "TLabel",
#     background="#FFFFFF",
#     font=("Arial", 12)
# )

# # ---------------- Main Frame ----------------

# main_frame = tk.Frame(
#     root,
#     bg="white",
#     bd=2,
#     relief="groove",
#     padx=25,
#     pady=20
# )
# main_frame.pack(padx=25, pady=20, fill="both", expand=True)

# heading = tk.Label(
#     main_frame,
#     text="STUDENT REGISTRATION FORM",
#     font=("Arial", 20, "bold"),
#     fg="#154360",
#     bg="white"
# )
# heading.grid(row=0, column=0, columnspan=2, pady=20)

# # ---------------- Helper Function ----------------

# def create_label(text, row):
#     tk.Label(
#         main_frame,
#         text=text,
#         font=("Arial", 12, "bold"),
#         bg="white",
#         fg="#2C3E50"
#     ).grid(row=row, column=0, sticky="w", padx=10, pady=10)

# def create_entry(variable, row, show=None):
#     entry = tk.Entry(
#         main_frame,
#         textvariable=variable,
#         font=("Arial", 12),
#         width=30,
#         relief="solid",
#         bd=1,
#         show=show
#     )
#     entry.grid(row=row, column=1, padx=10, pady=10, ipady=5)
#     return entry

# # ---------------- Personal Details ----------------

# create_label("Enter User Name:", 1)
# username = create_entry(un, 1)

# create_label("Enter Gmail:", 2)
# email = create_entry(em, 2)

# create_label("Mobile Number:", 3)
# mobile = create_entry(no, 3)

# # ---------------- Gender ----------------

# create_label("Select Gender:", 4)

# gender_frame = tk.Frame(main_frame, bg="white")
# gender_frame.grid(row=4, column=1, sticky="w")

# tk.Radiobutton(
#     gender_frame,
#     text="Male",
#     variable=gender,
#     value="Male",
#     bg="white",
#     font=("Arial", 12)
# ).pack(side="left", padx=10)

# tk.Radiobutton(
#     gender_frame,
#     text="Female",
#     variable=gender,
#     value="Female",
#     bg="white",
#     font=("Arial", 12)
# ).pack(side="left", padx=10)

# # ---------------- Education ----------------

# create_label("Select Education:", 5)

# education = ttk.Combobox(
#     main_frame,
#     values=["None", "SSC", "HSC", "Diploma",
#             "BE", "BCA", "BCS", "BA"],
#     textvariable=edu,
#     state="readonly",
#     width=28,
#     font=("Arial", 12)
# )
# education.grid(row=5, column=1, padx=10, pady=10)

# # ---------------- Age ----------------

# create_label("Select Age:", 6)

# age = tk.Spinbox(
#     main_frame,
#     from_=15,
#     to=50,
#     textvariable=Student_age,
#     font=("Arial", 12),
#     width=28
# )
# age.grid(row=6, column=1, padx=10, pady=10, ipady=5)

# # ---------------- Skills ----------------

# create_label("Select Skills:", 7)

# skill_frame = tk.Frame(main_frame, bg="white")
# skill_frame.grid(row=7, column=1, sticky="w")

# tk.Checkbutton(
#     skill_frame, text="Python",
#     variable=p, bg="white",
#     font=("Arial", 11)
# ).grid(row=0, column=0, padx=5)

# tk.Checkbutton(
#     skill_frame, text="HTML",
#     variable=h, bg="white",
#     font=("Arial", 11)
# ).grid(row=0, column=1, padx=5)

# tk.Checkbutton(
#     skill_frame, text="SQL",
#     variable=s, bg="white",
#     font=("Arial", 11)
# ).grid(row=1, column=0, padx=5)

# tk.Checkbutton(
#     skill_frame, text="JavaScript",
#     variable=j, bg="white",
#     font=("Arial", 11)
# ).grid(row=1, column=1, padx=5)

# # ---------------- Password ----------------

# create_label("Password:", 8)
# Password = create_entry(pass1, 8, show="*")

# create_label("Verify Password:", 9)
# verify_password = create_entry(pass2, 9, show="*")

# # ---------------- Submit Function ----------------

# def Display():

#     if not all([
#         un.get().strip(),
#         em.get().strip(),
#         no.get().strip(),
#         pass1.get(),
#         pass2.get()
#     ]):
#         messagebox.showwarning(
#             "Warning",
#             "Please Fill All Required Fields!"
#         )
#         return

#     if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", em.get().strip()):
#         messagebox.showerror("Error", "Enter a Valid Email Address!")
#         return

#     if not re.fullmatch(r"\d{10}", no.get().strip()):
#         messagebox.showerror("Error", "Enter a Valid 10 Digit Mobile Number!")
#         return

#     if pass1.get() != pass2.get():
#         messagebox.showerror(
#             "Error",
#             "Password Does Not Match!"
#         )
#         return

#     if len(pass1.get()) < 8:
#         messagebox.showwarning(
#             "Weak Password",
#             "Password Must Contain At Least 8 Characters!"
#         )
#         return

#     if edu.get() == "None":
#         messagebox.showwarning("Warning", "Please Select Education!")
#         return

#     skills = []

#     if p.get():
#         skills.append("Python")
#     if h.get():
#         skills.append("HTML")
#     if s.get():
#         skills.append("SQL")
#     if j.get():
#         skills.append("JavaScript")

#     if not skills:
#         messagebox.showwarning("Warning", "Please Select At Least One Skill!")
#         return

#     details = f"""
# Registration Successful!

# Username: {un.get()}
# Email: {em.get()}
# Mobile: {no.get()}
# Gender: {gender.get()}
# Education: {edu.get()}
# Age: {Student_age.get()}
# Skills: {', '.join(skills)}
# """

#     messagebox.showinfo("Success", details)

#     # Do not print or store passwords in plain text.


# # ---------------- Reset Function ----------------

# def Reset():

#     un.set("")
#     em.set("")
#     no.set("")
#     pass1.set("")
#     pass2.set("")

#     gender.set("Male")
#     edu.set("None")
#     Student_age.set(20)

#     p.set(0)
#     h.set(0)
#     s.set(0)
#     j.set(0)

#     messagebox.showinfo("Reset", "All Fields Have Been Cleared!")


# # ---------------- Exit Function ----------------

# def Exit():

#     answer = messagebox.askyesno(
#         "Exit",
#         "Are You Sure You Want To Exit?"
#     )

#     if answer:
#         root.destroy()


# # ---------------- Buttons ----------------

# button_frame = tk.Frame(main_frame, bg="white")
# button_frame.grid(row=10, column=0, columnspan=2, pady=25)

# tk.Button(
#     button_frame,
#     text="Submit",
#     command=Display,
#     bg="#27AE60",
#     fg="white",
#     font=("Arial", 12, "bold"),
#     width=12,
#     cursor="hand2",
#     relief="flat",
#     padx=10,
#     pady=8
# ).pack(side="left", padx=10)

# tk.Button(
#     button_frame,
#     text="Reset",
#     command=Reset,
#     bg="#3498DB",
#     fg="white",
#     font=("Arial", 12, "bold"),
#     width=12,
#     cursor="hand2",
#     relief="flat",
#     padx=10,
#     pady=8
# ).pack(side="left", padx=10)

# tk.Button(
#     button_frame,
#     text="Exit",
#     command=Exit,
#     bg="#E74C3C",
#     fg="white",
#     font=("Arial", 12, "bold"),
#     width=12,
#     cursor="hand2",
#     relief="flat",
#     padx=10,
#     pady=8
# ).pack(side="left", padx=10)

# root.mainloop()

