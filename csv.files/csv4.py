import csv
fields=["empid","empname","gender","department","role","age","salary"]
def Create_file():
    with open("Employee.csv","w",newline="") as files:
        csvWriter=csv.DictWriter(files,fieldnames=fields)
        csvWriter.writeheader()
        files.close()

def write_record():
    with open("Employee.csv","a",newline="") as file:
        csvWriter=csv.DictWriter(file,fieldnames=fields)
        emp={}
        empid=int(input("Enter empid:"))
        empname=input("Enter empname:")

        emp.update({"empid":empid,"empname":empname})
        gender=input("Enter gender:")
        if gender in ("Male","Female"):
            emp.update({"gender":gender})
        else:
            print("Invalid gender,Enter Male or Female")

        departement=input("Enter Departement:")
        if departement in ("Sales","Logies","Marketing","IT","support"):
            emp.update({"departement":departement})
        else:
            print("Invalid department")

        role=input("Enter role of employee:")
        if role in ("Software Enginnering","Backend Developer","Frontend Developer","Marketing","IT","sales manager"):
            emp.update({"role",role})
        else:
            print("Invalid role")

        age=int(input("Enter age of employee:"))
        if age>=22 and age<50:
            emp.update({"age":age})
        else:
            print("Invalid Age")

        salary=float(input("Enter salary of the employee:"))
        if salary<=2000 and salary<100000:
            emp.update({"salary":salary})
        else:
            print("Invalid Salary")
        csvWriter.writerow(emp)

        file.close()

def Read_data():
    with open("Employee.csv","r") as infile:
        csvReader=csv.DictReader(infile)
        records=list(csvReader)

        if len(records)==0:
            print("No Records")
        else:
            return records

def Checkempid(id):
    found=False
    allrecords=Read_data()
    for r in allrecords:
        if id==int(r["empid"]):
            print(r)
            found=True
    if found==False:
        print("No Records Found")

def Male_salary(g,s):
    records=Read_data()
    for r in records:
        if r["gender"]==g and float(r["salary"])>s:
            print(r)

def display_asending():
    records=Read_data()
    temp=dict()
    for i in range(len(records)):
        for j in range(i+1,len(records)):
            if records[i]["empname"]>records[j]["empname"]:
                temp=records[i]
                records[i]=records[j]
                records[j]=temp
    for r in records:
        print(r)

def display_descending():
    records=Read_data()
    temp=dict()
    for i in range(len(records)):
        for j in range(i+1,len(records)):
            if records[i]["salary"]<records[j]["salary"]:
                temp=records[i]
                records[i]=records[j]
                records[j]=temp
    for r in records:
        print(r)

Create_file()
write_record()
Checkempid(4)
Male_salary("Male",35000)
display_asending()
display_descending()


